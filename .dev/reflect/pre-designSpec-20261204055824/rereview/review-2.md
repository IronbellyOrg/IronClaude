review: 2 of 3

# Reflect review 2 of 3: revised plan for issue 770

Reviewer: reflect-reviewer agent, opus class. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-063851/TASK-WF-designSpec-20261204-063851.md`; baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md`; prior: `REPORT.md` and `adversarial/merged-output.md`.

**Verdict: FAIL, 1 blocking finding (F1).** The three prior blocking findings are each resolved in what they asked for. But the B1 repair adds a new contradiction: Task 4 now says two different things should happen to an invalid launch prompt. There are also three new Medium findings (F2 to F4) and one minor one (F5), and all four come from the revision.

## Step 1: Evidence block (from `rereview/plan.diff-w.txt`)

Diff hunk 6c6 (front matter): BEFORE `slug: TASK-WF-designSpec-20261204-055333`; AFTER `slug: TASK-WF-designSpec-20261204-063851`.

Diff hunk 60c60 (Task 4 body; only the changed sentences are quoted)
- BEFORE (baseline): "For level `none`: stage `implement` is `stage-no-brief`; any other stage goes to `approval_record.adopt_show(approvals_dir, issue, stage)`, where ..."
- AFTER (candidate): "Before any classification or adoption lookup, and for every source (entry prompt, kept line and `next-steps.md`), check the stage against `research`, `spec`, `plan`, `implement`, `debug` and the level against `none`, `worktree`, `full`, `full-submit`: a value outside them (blank and upper case included) is `level-unknown`, the existing word, so the seven words stay seven; an `ApprovalError` with reason `bad-stage` is also `level-unknown`, and any other per-item exception is a `report` row, never an abort of the listing (finding B1)." and "For level `none`: stage `implement` is `stage-no-brief`; only `research`, `spec`, `plan` and `debug` go to `approval_record.adopt_show(approvals_dir, issue, stage)`, where ..."

Diff hunk 64c64 (Task 4 test bullet; only the added text is quoted)
- AFTER (candidate): "an unknown, a blank and an upper-case stage and level (each in the entry prompt, the kept line and `next-steps.md`) are `level-unknown` and never reach `adopt_show`; a `bad-stage` error and a per-item exception become a row and the rest of the listing still prints (finding B1);"

Diff hunk 76c76 (Task 5 read-only test)
- BEFORE (baseline): "A read-only test runs `build` with `subprocess.run`, `subprocess.Popen`, `socket.socket`, `os.rename`, `os.replace`, `os.remove` and `os.unlink` patched to raise, and compares a snapshot (names, sizes, modification times) of the state, approvals and worktrees directories before and after: they are identical."
- AFTER (candidate): "A read-only test runs `build` with `subprocess.run`, `subprocess.Popen`, `socket.socket`, `os.rename`, `os.replace`, `os.remove`, `os.unlink`, `Path.write_text`, `Path.write_bytes`, `os.mkdir`, `os.makedirs`, and `builtins.open` and `os.open` (the last two only when called with write, append or create flags, so `Path.read_bytes`, `read_text` and `os.lstat` keep working) patched to raise, and compares a recursive snapshot ... of the state, approvals and worktrees directories and the `launch_cwd` tree before and after: they are identical. The same patches and snapshot are applied to the verb run through `CliRunner` in `tests/issue_pipeline/test_pending_list_cli.py` once Task 6 registers it (finding B2)."

Diff hunk 114c114 (Task 8 acceptance)
- BEFORE (baseline): "A search of `src/` and `docs/` finds no sentence that says the sweep notices or finds `result.md` or `stage.md`; the only remaining `/sc:sweep` mentions are the ones that describe what the sweep reads (WC-16, WC-19 and the never-as-worker list)."
- AFTER (candidate): "A search of `src/` and `docs/` finds no sentence that names `/sc:sweep` together with `result.md` or `stage.md` and says the sweep notices or finds the file; other `/sc:sweep` mentions stay, since the sweep command is not changed (finding B3)."

No other line changed. The two `source.md` copies differ only by the appended "Revision 1" section (to-do `source.md:190-194`).

## Prior blocking findings, checked against the AFTER text only

- B1: resolved. `Stage: bogus` or `Stage: Spec` in `next-steps.md` is checked against the closed lists first, becomes `level-unknown` and never reaches `adopt_show` (candidate:60). Only `research`, `spec`, `plan` and `debug` reach `adopt_show`, matching `source.md:97`. `bad-stage` maps to `level-unknown` and other per-item failures become `report` rows, matching `source.md:104`. No eighth word is added, so the seven-word Constraint (candidate:23) holds. `implement` still gives `stage-no-brief` (`source.md:115`). The repair does introduce new defects: F1, F2 and F3.
- B2: resolved. Every file-write function the card named is patched, the snapshot is recursive and covers `launch_cwd`, and the command is also run through `CliRunner`. The test can pass, because every read the command needs gets through the patches (`record.py:431` `read_bytes`; `approval_record.py:210-217` `os.lstat` and `read_bytes`; `cycle.py:1996` `read_text`; `cycle.py:216-218` `open(path, "rb")`; nothing on that path calls `mkdir`; the only `makedirs` in `record.py` is at `:1013`, store initialization). Two leftovers: F4 and F5.
- B3: resolved. Four sentences match "names `/sc:sweep` together with `result.md` or `stage.md`": `WORKER-CONTRACT.md:445` and `:454` (replaced by Task 7) and `docs/designs/issue-watcher-status-pipelines.md:91` and `docs/designs/issue-closeout-coordinator-route.md:34` (replaced by Task 8). The other `/sc:sweep` mentions name neither file; `issue-closeout-coordinator-route.md:22` says "sweep probes" and does not name `/sc:sweep`. After Tasks 7 and 8 the check passes without touching `wake.md`, the sweep package, or the sweep skill or command (candidate:115).

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|---|---|---|---|---|
| F1 | Regression (introduced by the B1 repair) | candidate:64 vs candidate:60 | **Blocking (Decision).** Affected action: classifying an entry prompt that carries an unknown, blank or upper-case stage or level. The new test bullet requires such a prompt to give `level-unknown` and never reach `adopt_show`. But Task 4 still says "a set but invalid prompt is `launch-prompt-invalid`", and spec section 5 step 3.1 says the same. These prompts are set but invalid: `PROMPT_PATTERN` accepts only the five lower-case stages and four levels, so `prompt_allowed` is false and `parse_prompt` returns `None` (Task 2's acceptance requires `None` for an unknown stage). Also, `parse_prompt` gives no stage to check, so the "before any classification, for every source (entry prompt ...)" check has nothing to run on unless the implementer writes a second parser for invalid prompts, which no text describes. Whichever word the code gives, one stated text fails. The kept-line part is weaker but similar: no text says what an unparsable kept line gives. Origin: the card's B1 fix text listed "entry prompt" among the sources, and the revision copied that into both the task text and the test bullet. | candidate:60 "a set but invalid prompt is `launch-prompt-invalid`"; candidate:64; candidate:43 (Task 2); `source.md:111`; `src/superclaude/cli/issue_watch/launch.py:33-52` | HIGH |
| F2 | Drift (introduced by the revision) | candidate:60 | **Medium.** "Any other per-item exception is a `report` row" names no `word`, and the Constraint (candidate:23) allows exactly seven words, none of which means a general failure (example: `os.lstat` raising `PermissionError` inside `_read_row`). | candidate:23; candidate:60; `approval_record.py:210-213` | MEDIUM |
| F3 | Drift (introduced by the revision) | candidate:60 | **Medium.** The new check says any stage "outside" the five words, "blank ... included", is `level-unknown`. Governed Ready claims legitimately have no stage (`parse_prompt` returns `None` for them, `declared` returns `None` when the line is absent). If `None` is read as "outside", every governed Ready claim becomes a `level-unknown` report row instead of being counted in `counts.governed`. | candidate:39 (Task 2); candidate:60; `source.md:102` | MEDIUM |
| F4 | Drift (introduced by the B2 repair) | candidate:76 vs candidate:86, 88-92 | **Medium.** The command-level read-only test is placed in Task 5's acceptance, conditional on "once Task 6 registers it". Tasks run in source order, so when Task 5 is checked the CLI file does not exist yet. Task 6's own text and acceptance never mention the read-only run. | candidate:76; candidate:86; candidate:90; `source.md:131` | MEDIUM |
| F5 | Drift (introduced by the B2 repair) | candidate:76 | **Note-level test strength (MINOR).** Patching `builtins.open` does not cover `io.open`, which `Path.open` calls; the filter names only "write, append or create flags", so whether `O_RDWR` counts is unstated (`FileStore.lock` opens with it). The recursive snapshot still catches writes inside the watched folders. | candidate:76; `record.py:468` | LOW |

## Adherence summary

- Changed lines and dependents checked: Constraints line 23, Task 2 at line 43, Task 4 at lines 60 and 64, Task 5 at line 76, Task 6 at lines 86 and 90, Task 7 at line 100, Task 8 at lines 111, 114 and 115.
- Prior blocking findings: 3 resolved, 0 open, 0 regressed.
- New findings: 1 Blocking (F1), 3 Medium (F2 to F4), 1 minor (F5). M1 to M6, N1 and N2 were not re-reported; the Task 8 versus Task 7 dependency order was not reported because the prior debate dropped it as a non-defect.

## Notes

- Not checked: whether `io.open` is the same object as `builtins.open` in the project's Python version. F5 rests on `pathlib` calling `io.open`.
- Nothing was run.

Recommendation: repair only F1 before review 3. The smallest correct fix is to limit the new validation to `next-steps.md` (and say that an unparsable kept line falls through) and remove "the entry prompt" from the test bullet at candidate:64. The closed prompt pattern already rejects bad words there and gives `launch-prompt-invalid`, as the spec says.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "an unknown, a blank and an upper-case stage and level (each in the entry prompt, the kept line and `next-steps.md`) are `level-unknown` and never reach `adopt_show`", "refs": ["TASK-WF-designSpec-20261204-063851.md:60", "TASK-WF-designSpec-20261204-063851.md:43", "source.md:111", "src/superclaude/cli/issue_watch/launch.py:33-52"], "claim": "An entry prompt with an unknown, blank or upper-case stage or level is a set but invalid prompt, which Task 4 and spec section 5 step 3.1 classify as launch-prompt-invalid, while the new Task 4 acceptance requires level-unknown, so one stated text must fail."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "any other per-item exception is a `report` row, never an abort of the listing", "refs": ["TASK-WF-designSpec-20261204-063851.md:23", "src/superclaude/cli/issue_pipeline/approval_record.py:210-213"], "claim": "No word from the closed seven-word set is named for a general per-item exception, so the implementer must either add an eighth word against the Constraint or reuse a word that misdescribes the failure."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a value outside them (blank and upper case included) is `level-unknown`", "refs": ["TASK-WF-designSpec-20261204-063851.md:39", "source.md:102"], "claim": "If an absent stage (None) is read as outside the closed set, every governed Ready claim becomes a level-unknown report row instead of being counted as governed."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "The same patches and snapshot are applied to the verb run through `CliRunner` in `tests/issue_pipeline/test_pending_list_cli.py` once Task 6 registers it", "refs": ["TASK-WF-designSpec-20261204-063851.md:86", "TASK-WF-designSpec-20261204-063851.md:90", "source.md:131"], "claim": "The command-level read-only test sits in Task 5's acceptance, which runs before the CLI exists, and Task 6's text and acceptance never carry it, so both tasks can pass with the spec's command-level test missing."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and `builtins.open` and `os.open` (the last two only when called with write, append or create flags", "refs": ["src/superclaude/cli/issue_watch/record.py:468"], "claim": "Patching builtins.open misses Path.open('w') through io.open, and the flag filter leaves O_RDWR (used by FileStore.lock) unstated, so a write or lock outside the snapshotted folders could pass the read-only test."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
```
