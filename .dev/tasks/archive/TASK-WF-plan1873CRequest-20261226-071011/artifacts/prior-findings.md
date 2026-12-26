review: 3 of 4

## In plain words

Background: this re-reviews the repaired plan for the third change request of part 01 of issue 1671 (the review experiment): the candidate list, the seeded draw, the trimming rule and the wider secret scan. All three earlier blocking faults are fixed. One new blocking fault came with the repair: the measurement record the plan cites is not in the new plan folder.
What each answer does: No answer needed. The repair loop puts the record back, then the last allowed review (4 of 4) runs.
Risks: run as is, the plan's one task that compares candidate counts points at a missing file, and the person approving the plan cannot open the evidence for how the secret pattern was chosen.

verdict: FAIL

| Status | Result |
|---|---|
| DONE | Re-checked the three earlier blocking faults and reviewed the changed lines. |
| NEXT | Copy the measurement record into the new plan folder, then run review 4. |

## Step 1: evidence block

These lines come from the `diff -w` output in the brief.

BEFORE (baseline)

```
< slug: TASK-WF-plan1873CRequest-20261226-062320
< - No made-up secret value in a saved record: every parametrised test of a secret shape has a fixed, short test id (`pytest.param(..., id=...)`), takes as its parameters only a shape with a placeholder for the value and the name of a place (pytest prints the arguments of a failing test, so the value is built inside the test body and is never a parameter or a fixture), works out its result (a truth value, or the list of refusal codes) on a line before its `assert`, and asserts on that result only, so that a failing run prints no test value. Task 6 scans every saved record of the package with the checker's own scan.
< - No model call and no network connection anywhere. Only `ftd/candidates.py` starts a process, and only `git`, with a fixed argument list and never through a shell. `ftd/casecheck.py`, `ftd/draw.py`, `ftd/trim.py`, `ftd/formats.py`, `ftd/difflines.py` and `prepare_cases.py` import no `subprocess`. Among the tests, three files start a process: the existing `tests/test_check_cases_command.py` (the check command, unchanged), and the new `tests/test_candidates.py` and `tests/test_prepare_cases_command.py` (`git` inside a repository they build in pytest's temporary folder, and the command itself). The `git` commands a test runs itself to build that repository use the same two environment settings as the program (next bullet) and give the author's name through the environment, so that no setting or hook of the machine is used. No test reads a ledger or a git object of the real repository.
< - Plan decision, how the program calls `git`, so that its output does not depend on the machine: every `git` call of `ftd/candidates.py` is made with the environment settings `GIT_CONFIG_GLOBAL` set to the null device and `GIT_CONFIG_NOSYSTEM` set to 1, which switch off the settings of the user and of the machine. The call for the diff text is `git -C <repository> -c diff.noprefix=false -c diff.mnemonicPrefix=false -c diff.suppressBlankEmpty=false -c core.quotepath=on diff --no-renames --no-color --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/ --unified=3 --inter-hunk-context=0 --diff-algorithm=myers --indent-heuristic --full-index <start> <end> -- <files>`. Known limit, stated and not repaired: a diff driver or an attribute set in the clone's own `.git/info/attributes`, and a `git` version that formats a diff differently, are not pinned; the backstops are that every candidate's diff text must pass the diff reader (reason `diff-unreadable` below) and that the checker reads every saved case.
< - A test writes `diff.noprefix` true and `diff.mnemonicPrefix` true into the made-up repository's own settings file and shows that `diff_text` returns the same text as before, that every new-side path line of it starts with `+++ b/`, and that `difflines.read_diff` reads it. A second test puts a settings file with `diff.noprefix` true where the user's settings are read from (through the environment of the test) and shows the same.
< - The same call twice gives equal records; the candidates given in reversed order give equal records; another seed gives a different assignment of candidates to slots.
< - Command tests: a run on a made-up candidate file exits 0 and writes a file that `formats.read_records` reads as `ftd-draw/1`; a second run with the same arguments gives the same bytes; a run with too few candidates exits 1, prints one line on the error stream and leaves an existing output file unchanged; a seed that is not an integer, a missing candidate file and a candidate file with a broken line each exit 2 with one line and no traceback.
< - `./artifacts/t6-artifact-scan.md` holds the result of one documented run that gives the text of every `.md` file under `./artifacts/` except itself to `casecheck.secret_lines` (the changed scan) and lists, per file, the number of matching lines; every number is 0. A file with a match is not kept: the task is not complete until the run that wrote it is taken again without the matching text.
< - `make test`, `make lint` and `make verify-sync` are each run once, in the normal environment, after every other criterion of this plan is met, each through `uv run superclaude evidence capture --kind command`, and saved as `./artifacts/t6-make-test.md`, `./artifacts/t6-make-lint.md` and `./artifacts/t6-make-verify-sync.md` with the command, the exit code and the closing summary lines, never the full log. `./artifacts/raw-records.md` lists each full log of more than 1,000 lines with its line count and sha256, as its capture summary gives them; such a log stays out of git. All three exit 0.
```

AFTER (candidate)

```
> slug: TASK-WF-plan1873CRequest-20261226-070308
> - No made-up secret value in a saved record: every parametrised test of a secret shape has a fixed, short test id (`pytest.param(..., id=...)`), takes as its parameters only a shape with a placeholder for the value and the name of a place (pytest prints the arguments of a failing test, so the value is built inside the test body and is never a parameter or a fixture), works out its result (a truth value, or the list of refusal codes) on a line before its `assert`, and asserts on that result only, so that a failing run prints no test value. The last step of Task 6 scans every `.md` file under `./artifacts/`, except its own result file, with the checker's own scan (M2).
> - No model call and no network connection anywhere. Only `ftd/candidates.py` starts a process, and only `git`, with a fixed argument list and never through a shell. `ftd/casecheck.py`, `ftd/draw.py`, `ftd/trim.py`, `ftd/formats.py`, `ftd/difflines.py` and `prepare_cases.py` import no `subprocess`. Among the tests, three files start a process: the existing `tests/test_check_cases_command.py` (the check command, unchanged), and the new `tests/test_candidates.py` and `tests/test_prepare_cases_command.py` (`git` inside a repository they build in pytest's temporary folder, and the command itself). The `git` commands a test runs itself to build that repository use the same two `GIT_CONFIG_` environment settings as the program (next bullet, M3) and give the author's name through the environment, so that no setting or hook of the machine is used. No test reads a ledger or a git object of the real repository.
> - Plan decision, how the program calls `git`, so that its output does not depend on the machine: every `git` call of `ftd/candidates.py` is made with the environment settings `GIT_CONFIG_GLOBAL` set to the null device and `GIT_CONFIG_NOSYSTEM` set to 1, which switch off the settings of the user and of the machine. Every such call also passes `-c core.attributesFile=<the null device>` and runs with the environment setting `GIT_ATTR_NOSYSTEM=1`, which switch off the attributes files (files that tell git how to treat particular files) of the user and of the machine; before it sets its own environment settings, the program removes every inherited environment variable whose name starts with `GIT_` (M3). The call for the diff text is `git -C <repository> -c core.attributesFile=<the null device> -c diff.noprefix=false -c diff.mnemonicPrefix=false -c diff.suppressBlankEmpty=false -c core.quotepath=on diff --no-renames --no-color --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/ --unified=3 --inter-hunk-context=0 --diff-algorithm=myers --indent-heuristic --full-index <start> <end> -- <files>`. Known limit, stated and not repaired: a diff driver or an attribute set in the clone's own `.git/info/attributes` or in a `.gitattributes` file in the working folder (M3), and a `git` version that formats a diff differently, are not pinned; the backstops are that every candidate's diff text must pass the diff reader (reason `diff-unreadable` below) and that the checker reads every saved case.
> - A test writes `diff.noprefix` true and `diff.mnemonicPrefix` true into the made-up repository's own settings file and shows that `diff_text` returns the same text as before, that every new-side path line of it starts with `+++ b/`, and that `difflines.read_diff` reads it. A second test puts a settings file with `diff.noprefix` true where the user's settings are read from (through the environment of the test) and shows the same. A third test puts a per-user attributes file that marks the candidate's file `-diff` where git reads it (through the environment of the test) and gets the same candidate record and the same diff text (M3).
> - The same call twice gives equal records; the candidates given in reversed order give equal records; another seed gives a different assignment of candidates to slots. Two calls with the same candidates, seed and a non-empty list of rejections also give equal records (M1).
> - Command tests: a run on a made-up candidate file exits 0 and writes a file that `formats.read_records` reads as `ftd-draw/1`; a second run with the same seed and candidate file, written to another output file, ends with exit code 0 and gives the same bytes (M1); a run with too few candidates exits 1, prints one line on the error stream and leaves an existing output file unchanged; a seed that is not an integer, a missing candidate file and a candidate file with a broken line each exit 2 with one line and no traceback.
> - (M1) A command test runs `draw` twice with the same seed, candidate file and a valid rejections file, the two runs writing to two different output files; each ends with exit code 0 and the two files are equal. The rejections file rejects a candidate that holds a slot in the run without rejections, the candidate list has at least one spare, and the test asserts that this slot now holds another candidate and that the rejected candidate's record has `use` `rejected`.
> - `./artifacts/t6-artifact-scan.md`, written in the last step of Task 6, after every other criterion of this plan, the three make checks included (M2), holds the result of one documented run that gives the text of every `.md` file under `./artifacts/`, subfolders included (M2), except itself to `casecheck.secret_lines` (the changed scan) and lists each file it read with its number of matching lines (M2); every number is 0. A file with a match is not kept: the task is not complete until the run that wrote it is taken again without the matching text. Exception (M2): a match in `t6-make-test.md`, `t6-make-lint.md` or `t6-make-verify-sync.md` is not repaired by the executor: the record is deleted, and the executor stops and reports to the coordinator. The scan does not cover files saved under `./artifacts/` after Task 6 has ended (M2).
> - `make test`, `make lint` and `make verify-sync` are each run once, in the normal environment, after every other criterion of this plan is met except the record scan (`./artifacts/t6-artifact-scan.md`, M2), each through `uv run superclaude evidence capture --kind command`, and saved as `./artifacts/t6-make-test.md`, `./artifacts/t6-make-lint.md` and `./artifacts/t6-make-verify-sync.md` with the command, the exit code and the closing summary lines, never the full log. `./artifacts/raw-records.md` lists each full log of more than 1,000 lines with its line count and sha256, as its capture summary gives them; such a log stays out of git. All three exit 0.
```

## Earlier blocking faults

All line numbers are in the revised plan.

- **M1 (no test ran the draw twice with a rejections file): resolved.** Line 127 adds the function test. Line 134 adds the command test with two output files, exit code 0, a rejected slot holder, a spare and a check that the slot changed.
- **M2 (records saved after the only secret scan): resolved.** Line 188 makes the scan the last step, covering subfolders, listing each file and saying what it does not cover. Line 192 puts the three make checks before it, so there is no circular order. I searched the new plan folder with the secret patterns rebuilt from the code and found no match.
- **M3 (git attributes files could change the saved diff): resolved.** Line 29 switches off both attributes files on every git call, removes inherited `GIT_` variables and names the working-folder `.gitattributes` as a known limit. Line 83 adds the per-user attributes test.

## New blocking fault

**F1. Blocking (Missing), origin=changed: the measurement record is not in the new plan folder.**

- **What is wrong:** the plan cites `./artifacts/plan-measurement.md` on lines 37, 40, 41, 42, 43, 45, 109 and 150. The new folder's `artifacts/` holds only `old-plan.md`, `plan.diff`, `prior-findings.md` and `revision-log.md`.
- **Changed line it depends on:** `slug: TASK-WF-plan1873CRequest-20261226-070308`. The repair moved the plan to a new folder, so `./artifacts/` now points there.
- **Where it came from:** the repair tool's placement step writes only those four files (`/home/coder/.claude/skills/sc-workflow-protocol/scripts/remediate.py:1181-1194`).
- **Affected actions:**
  - Task 3 (line 109) names the file as the source of the numbers it must compare against.
  - Line 42 departs from the request's order that a task measure every secret-scan option, and names this file as the replacement evidence. The person approving that departure cannot open it.
- **The case for a lower grade:** line 109 repeats the numbers in brackets, and the file still exists in the archived folder. I grade it blocking because the option comparison the request ordered is delivered only through this record, and the plan folder does not have it.
- **Repair:** copy `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/archive/TASK-WF-plan1873CRequest-20261226-062320/artifacts/plan-measurement.md` into `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-070308/artifacts/`.
  - A later repair or medium-fault pass creates another new folder, so the copy must be made after that placement step.
  - A copy alone leaves the plan text unchanged, and the re-review rules keep a fault open on an empty diff. Review 4 therefore needs to be told to check that the file exists, or the plan needs one sentence naming where the record is.

## Follow-up candidates

**F2. Medium, origin=changed: nothing tests the removal of inherited `GIT_` variables.**

- Line 29 requires the removal, but the three settings tests on line 83 never set such a variable. A program that skips it passes every planned check, and an inherited `GIT_DIFF_OPTS` would then change the saved diff (the earlier review's trial showed this).
- The request itself does not name these variables, so this is not blocking.
- Repair: one test that sets `GIT_DIFF_OPTS` and expects the same diff text. The tests' own git commands should drop inherited `GIT_` variables too.

## What I covered

- **Read:** the brief, the re-review prompt and findings-block rules, the revised plan, the earlier report, `source.md`, `ftd/casecheck.py`, the two secret-pattern sources, the repair tool's placement step and the archived measurement record.
- **Self-check:** I searched for a distinctive part of each quoted line, not the whole line. Every AFTER quote was found in the revised plan and every BEFORE quote in the baseline.
- **Not done:** I ran no command, neither `diff` nor git, so the git behaviour rests on the plan's text and the earlier review's trial. I did not re-check the earlier medium findings or notes.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "the numbers of the second measurement in ./artifacts/plan-measurement.md", "anchor2": "The options were measured while the plan was written, and the record is ./artifacts/plan-measurement.md", "refs": ["source.md:65", "source.md:116"], "claim": "Blocking (Missing): the revised plan folder has no artifacts/plan-measurement.md, so Task 3's named source and the only record of the secret-scan option comparison the request ordered are absent from the package."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the program removes every inherited environment variable whose name starts with `GIT_`", "refs": ["FR-32"], "claim": "Medium: no planned test sets an inherited GIT_ variable, so a program that does not remove them passes every check and could save a diff that depends on the caller's environment."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
```
