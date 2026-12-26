# Refactoring Plan: Merge into Base (Variant 1)

## Overview

- Base: `variant-1-original.md` (sonnet:analyzer card). Incorporated: `variant-2-original.md` (haiku:qa card).
- Output: `.dev/reflect/pre-regenerateSource-20261225033401/adversarial/merged-reflection-card.md`
- Planned changes: 12. Overall risk: Medium (two grades change, one finding is restored against the advocates' final agreement, and corrections are added to every blocking finding).
- "The plan" below means the reviewed plan `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md`; "the source" is `source.md` in the same folder.
- Rule for every change: a finding states the defect, the evidence with file and line, the consequence, and (for blocking findings) a part headed "Correction the plan needs". The corrections come from the debate and from the fault check of Round 2.5 (`invariant-probe.md`), whose eight open HIGH items are faults in the obvious repair, so each correction below already answers them. Corrections stay inside the plan's fixed limits: forward-only, never reset or stash, nothing switched on, no default target branch, tests only on temporary repositories.

### Final finding list (every finding of both cards, exactly once)

| Merged id | Grade | Title | Sources |
|---|---|---|---|
| F1 | Blocking (Safety) | The engine lock is not the one the scheduled job takes | Variant 1 F1, Variant 2 F2 |
| F2 | Blocking (Decision) | The git filter rejects the update call | Variant 1 F2, Variant 2 F1 |
| F3 | Blocking (Decision) | The start check can test a different copy of superclaude, and tests too little | Variant 1 F3, Variant 2 F3 |
| F4 | Blocking (Safety) | The command's own time limit can kill the update part way and then print nothing | Variant 1 F4 |
| F5 | Blocking (Decision) | The check that status leaves the git index alone cannot show it | Variant 1 F5, Variant 2 F4 |
| F6 | Blocking (Decision) | The "nothing calls it" test is narrower than the boundary it proves | Variant 1 F10, Variant 2 F5 |
| F7 | Medium | Existing page text becomes false and no task corrects it | Variant 1 F6, Variant 2 F6 |
| F8 | Medium | The branch is not checked again once the locks are held | Variant 1 F7 |
| F9 | Medium | A file deleted locally and not staged has no test | Variant 1 F8 |
| F10 | Medium | The run-ledger lock sentence is wrong for the job that runs Coordinator code, and the lock is held longer than needed | Variant 1 F9 |
| F11 | Medium | The fetch sentence is too narrow | Variant 1 F11 |
| F12 | Medium | A fetch that times out has two outcomes | Variant 1 F12 |
| F13 | Note | "No absolute path" against the required install path | Variant 1 F13 |

Counts: 6 blocking, 6 medium, 1 note. No finding carries the reviewer label HIGH in the sense of the findings block (no severity CRITICAL).

## Planned Changes

### Change 1: Header, verdict and definitions

- Target: top of the card.
- Approach: replace. Title "Merged review card (second review of the regenerated plan)"; `verdict: FAIL`; the confidence line is dropped (the merged card carries no self-reported confidence); one paragraph: "The plan should not be executed as written: six blocking findings, six medium, one note." Then a short "Terms" list in plain words: engine tick (the job the schedule starts every minute), engine lock, run ledger, git index, fast-forward, start check, "the plan", "the source".
- Rationale: both cards agree on FAIL; Variant 1's definitions are kept (base strength).
- Risk: Low.

### Change 2: F1, engine lock (merge of Variant 1 F1 and Variant 2 F2)

- Target: finding F1.
- Approach: modify. Keep Variant 1's bullets and consequence; add from Variant 2 that the tests at plan lines 107 to 109 take the same checkout-derived lock and so prove agreement with the updater, not exclusion of the job. Evidence: plan line 96; `src/superclaude/cli/engine/worker.py:556-562`; `src/superclaude/cli/engine/state.py:127-129`; the schedule line as read on 2026-12-25 (the Coordinator checkout's own program run with `--root /home/coder/workspaces/IronClaude`, also recorded at `docs/developer-guide/sweep-engine-runbook.md:38`); source line 65. Grade: Blocking (Safety); Decision would also hold.
- Correction the plan needs (answers INV-001 and INV-007):
  - `branch-update` takes a required option `--engine-root` (the folder the scheduled engine job scans; it must exist; no default), and `fast_forward` takes `engine_root`. The lock is `tick_lock(root_key(<resolved engine root>), state_home)`.
  - The printed answer of `branch-update` gains the key `engine_root`.
  - Tests: the engine-busy case holds the lock of an engine root that is a different folder from the checkout; one case shows that holding the lock keyed on the checkout path itself does not give `engine-busy`; the both-locks-held case uses the engine root's key.
  - The page's "Limits" part says in plain words: the engine lock only stops an update from overlapping a tick that already holds the lock for that folder; a job loads its code before it asks for a lock, so a job that starts during an update can load a mix of old and new files; the state folder must be the scheduled job's own (the default, unless `--state-home` is given); a job started with `--workspace` takes one lock per project and is not covered. No sentence of the page may say that the locks keep a job out.
- Risk: Medium (adds an option and a key).

### Change 3: F2, git filter (merge of Variant 1 F2 and Variant 2 F1)

- Target: finding F2.
- Approach: modify. Keep Variant 1's text; add Variant 2's point that the recording test at plan line 111 must describe the same argument layout. Evidence: plan lines 62, 96, 111.
- Correction the plan needs (answers INV-009): no `-c` setting in the update call. The call is `merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>`, passed through the unchanged gate (the six commands and the fixed options stay as they are). The recording test asserts that every `merge` call carries all three options. The case with `merge.autoStash` set to true in the clone stays.
- Risk: Low.

### Change 4: F3, start check (merge of Variant 1 F3 and Variant 2 F3)

- Target: finding F3.
- Approach: modify. Single ground Decision (Variant 1's findings block said "safety"; its advocate conceded). Drop Variant 1's unverified example that `/home/coder/.local/bin/superclaude` is a separate install (conceded in Round 1) and say instead: the default check uses the interpreter that runs the command, and nothing ties that interpreter to the updated checkout. Add from Variant 2: the injected failing check (plan line 110) and the patched default (plan line 128) prove exit handling only. Add from the fault check: importing `superclaude.cli.main` does not load the engine's modules, which are imported only when a tick runs (`src/superclaude/cli/engine/registry.py:13-31`, `src/superclaude/cli/engine/cli.py:105-110`).
- Correction the plan needs (answers INV-005 and INV-006):
  - `branch-update` takes the option `--python` (the interpreter of the installed copy that runs the checkout's code; default `<worktree-path>/.venv/bin/python`), and `fast_forward` takes `python`.
  - Before any lock is taken: that interpreter must exist and, run in a new process with the checkout as working folder, must report that the `superclaude` package it finds lies inside the resolved checkout path (found without importing the command line). Otherwise the result is `updated` false with the new reason `start-check-unavailable`, nothing changed and no lock taken.
  - After the update the default check runs that interpreter in a new process with the checkout as working folder, imports `superclaude.cli.main` and calls `superclaude.cli.engine.registry.modules()`, with a time limit of 60 seconds. A non-zero exit or a timeout gives `starts` false.
  - `start_check` stays as a test-only argument of the function: when given it replaces both checks. The command has no option for it.
  - Tests: no interpreter at the default path gives `start-check-unavailable` with the head commit unchanged and no lock file created; an interpreter whose `superclaude` lies outside the checkout (the test's own interpreter on a plain clone) gives `start-check-unavailable`; a clone that holds a small stand-in `superclaude` package (with `cli/main.py` and `cli/engine/registry.py` whose `modules()` imports one module) is updated by a commit that makes that one module raise on import, and the result is `updated` true with `starts` false; the same stand-in with a harmless commit gives `starts` true.
  - The page lists the reason `start-check-unavailable` and the option `--python`.
- Risk: Medium.

### Change 5: F4, update killed part way (Variant 1 F4)

- Target: finding F4.
- Approach: modify. Keep the defect; correct the ground: source line 76 and plan lines 45, 62 and 126 (not source line 75, which is about new code that no longer starts; corrected by both advocates). State that the helper the plan copies kills git when its 10 second limit expires (`src/superclaude/cli/sweep/probes.py:474-479`).
- Correction the plan needs (answers INV-002, INV-003 and INV-004):
  - Every git call except the update call has a time limit of 10 seconds; the update call has its own limit of 300 seconds.
  - When the update call times out, the function reads the head commit and returns an answer with the new reason `merge-interrupted`: `updated` is true only if the head commit differs from `from`, `from` and `to` are given (`to` null if the head cannot be read), `starts` is null, and `detail` says that files may be a mix of old and new and that a git lock file may remain. The command prints the line and exits 6. Exit 6 then means: the checkout needs a person, because the branch was updated and superclaude no longer loads, or because the update was interrupted.
  - The page gives eleven reasons (the nine, `start-check-unavailable` and `merge-interrupted`). It promises "nothing changed" for `git-refused` only when git itself refused. Its "Limits" part adds: an interrupted update can leave mixed files; a command that is killed from outside prints nothing and releases both locks while git may still be writing; while an update holds the locks, engine ticks for that folder are skipped and a `sweep ledger --add` call can time out and is then recorded late. Handing the lock to the git process is not built.
  - Tests: a patched gate that raises a timeout at the update call gives the reason `merge-interrupted` with `from` set; the command test prints that line and exits 6.
- Risk: Medium (two reasons added; every count of reasons in the plan changes from nine to eleven).

### Change 6: F5, index check (merge of Variant 1 F5 and Variant 2 F4)

- Target: finding F5.
- Approach: modify. Use Variant 2's narrower wording for the first half (one occurrence of a word cannot prove an assertion in every state test) and Variant 1's second half, reworded as its advocate did in Round 2: no listed case is guaranteed to fail when the protection is removed. Say that the git behaviour was reasoned and not run. Evidence: plan lines 66, 70, 83; source line 62.
- Correction the plan needs (answers INV-010): one named test changes the modification time of an unchanged tracked file as its last setup step (after every git command of the setup), reads the bytes of the index file (its path asked from git, so a linked worktree also works), calls `branch_state`, and asserts that the bytes are identical; then, as a control, it runs a plain `git status` itself and asserts that the bytes now differ. The state tests keep their before-and-after comparison of the index bytes. The acceptance criterion names these tests instead of counting the word "index".
- Risk: Low.

### Change 7: F6, "nothing calls it" test raised to blocking (Variant 2 F5 with Variant 1 F10)

- Target: Variant 1 F10 moves up to F6.
- Approach: modify. Grade Blocking (Decision), per C-005 and X-001 (conceded by Variant 1's advocate). Correct Variant 2's gap list: package hooks are inside the planned search; the gaps are `scripts/`, `.github/`, the other tracked places outside `src/superclaude/`, and the excluded folder `src/superclaude/cli/coord_standing/`, which holds `decide`, the command the workspace script calls on its schedule (`src/superclaude/cli/coord_standing/commands.py:3-4`). Evidence: plan lines 22, 128, 135; source line 60.
- Correction the plan needs (answers INV-008): the test names the places it reads (`src/`, `scripts/`, `plugins/`, `.github/`, `Makefile` and the tracked settings file under `.claude/`), asserts that each exists and that files were read, and searches them for `branch-update` and `fast_forward(`. Inside `src/superclaude/cli/coord_standing/` it allows only the definition in `branch.py` and, in `commands.py`, the `branch-update` command with exactly one call of `fast_forward(`.
- Risk: Low.

### Change 8: F7, false page text (merge of Variant 1 F6 and Variant 2 F6)

- Target: Variant 1 F6 becomes F7.
- Approach: keep Variant 1's wider finding (`docs/developer-guide/coordinator-standing-interface.md:9`, `docs/user-guide/cli-groups.md:119` and the exit-code list at line 129); add Variant 2's tag consumer-unknown. Medium.
- Risk: Low.

### Change 9: F8, F9, F11, F12, F13 carried over

- Target: Variant 1 F7, F8, F11, F12, F13 become F8, F9, F11, F12, F13.
- Approach: keep the text. F9 says plainly that the git behaviour was not run. F11 adds from the fault check (INV-011) that a clone whose fetch setting does not cover the target would leave `origin/<target>` old. Grades as recorded in the debate table (F8 and F12 stay Medium; Variant 2's advocate asked for Blocking and the reasons for Medium are given there).
- Risk: Low.

### Change 10: F10, ledger sentence restored (Variant 1 F9, against the advocates' final agreement)

- Target: Variant 1 F9 becomes F10.
- Approach: modify, using the orchestrator fact check in `debate-transcript.md`. Text: the schedule read on 2026-12-25 has two ledger lines; the rebuild line runs a separate install; the line that runs the Coordinator checkout's own program is `sweep ledger --add <run id>`, which holds the lock for its whole read and write (`src/superclaude/cli/sweep/ledger.py:697-719`), while only the rebuild locks just its final write (`:802-813`). So the sentence the plan puts in the page (plan line 45) is true of the rebuild and untrue of the job that runs Coordinator code. The schedule's own outer lock is another file (`/home/coder/.aidev/run-ledger.lock`), which the plan does not take. Second half: the update holds the ledger lock through the start check, so an `--add` call can time out after 10 seconds and is then recorded late, not lost (`src/superclaude/hooks/scripts/run-ledger-record.sh:14-17`). Replace "fail to record a run" with "record it late". Remove Variant 2's "found sound" entry on the ledger sentence. Medium.
- Risk: Medium (overrides the debate's final agreement; the evidence is a reading of the live schedule made by the orchestrator, stated as such).

### Change 11: Sections after the findings

- "Checked and found sound": Variant 1's list, plus Variant 2's items on command-only delivery, the concrete local-work cases, the unanswered questions and the user-guide test. Without Variant 2's ledger item.
- "Deviations": Variant 2's table rebuilt for F1 to F13 with the columns id, class, location, what diverged, grade. Every row is Drift (a departure of the plan from its source); the grade column uses Blocking, Medium or Note only.
- "Adherence summary": Variant 2's lines, with the counts 0 authorized expansion, 0 necessary deviation, 13 drift, 0 regression, and the sentence that completed-work adherence is not scored before execution.
- "Design inputs from the fault check": a table of INV-001 to INV-012 with status and the finding whose correction answers it (INV-001 and INV-007: F1; INV-009: F2; INV-005 and INV-006: F3; INV-002, INV-003 and INV-004: F4; INV-010: F5; INV-008: F6; INV-011: F11; INV-012: addressed).
- "Not checked": nothing was run by either reviewer; statements about git behaviour are reasoned; the schedule was read once, read-only, by the orchestrator.
- Risk: Low.

### Change 12: Rebuild the findings block

- Target: the last section, `## Findings block`.
- Approach: replace. One fenced block with the info string `findings-v2`, one JSON object per line for F1 to F13 with the keys of the base card (`id`, `severity`, `blocking`, `category`, `lens`, `claim`, `refs`, `citations`). F1 to F6 have `"blocking": true`; all of F1 to F12 have severity MAJOR and F13 MINOR. Citations use the plan and source paths of the base card with the line numbers given in the changes above. Then one line `merged_from: variant-1-original (base), variant-2-original`.
- Risk: Low.

## Changes NOT Being Made (with rationale)

| Diff point | Non-base approach | Rationale |
|---|---|---|
| C-001 ground | Variant 2 grades the engine lock Blocking (Decision) only | The base's Safety ground is kept, because code changes under a job that may be running; the grade is the same. |
| C-007 / X-002 | Variant 2: the ledger sentence is sound | Contradicted by the schedule as read on 2026-12-25 (fact check in the transcript). |
| Variant 2 advocate, Round 2 | F7 of Variant 1 (branch re-check) as Blocking (Decision) | Needs a branch switch inside a 10 second wait, is forward-only and loses nothing; an unstated guard is Medium under the grading check. |
| Variant 2 advocate, Round 2 | F12 of Variant 1 (fetch timeout) as Blocking (Decision) | Both readings give a defined result; Medium. |
| INV-004 guidance | Run the update in its own session and pass it the engine lock | Not called for by a reviewer finding; recorded as a stated limit in the correction of F4. |
| INV-003 guidance | Release the ledger lock before the start check | Belongs to the Medium finding F10, not to a blocking one. |
| Variant 1 header | `confidence: 0.9` | A merged card has no single reviewer's confidence. |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 2, 4, 5 | Medium | A correction asks the plan for more than the defect needs | Narrow the correction text; the finding stays |
| 7 | Low | A grade is too high | Lower F6 to Medium; counts become 5 and 7 |
| 10 | Medium | The schedule changes again after 2026-12-25 | The finding says the date and that the line is rewritten at boot |
| others | Low | Wording | Edit the card |

## Review Status

- Approval: auto-approved (not interactive)
- Timestamp: 2026-12-25T04:18:00Z
