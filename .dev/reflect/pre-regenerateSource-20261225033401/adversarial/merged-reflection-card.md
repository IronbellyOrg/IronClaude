<!-- Provenance: produced by /sc:adversarial; Base: variant-1-original (sonnet:analyzer); Merge date: 2026-12-25 -->
<!-- Source: Variant 1 header and Variant 2 header; Change 1 -->

# Merged review card (second review of the regenerated plan)

verdict: FAIL

The plan should not be executed as written: six blocking findings, six medium, one note.

<!-- Source: Variant 1 definitions; Change 1 -->
## Terms

- **The plan:** the reviewed work plan, `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md`. "Plan line" numbers point into it.
- **The source:** `source.md` in the same folder, the specification the plan was written from.
- **The page:** the documentation page about the Coordinator commands that the plan adds a section to (`docs/developer-guide/coordinator-standing-interface.md`).
- **Grades:** "Blocking" means the plan must be fixed before it is executed; "Safety" or "Decision" says why (risk of harm, or a wrong decision or check). "Medium" is a real defect that does not block. "Note" is a remark on form.
- **Engine tick:** the job that the schedule (cron, the system's timer) starts every minute.
- **Engine lock:** the lock that job takes so that two ticks for one folder do not run at once. A lock is a marker that only one program can hold at a time.
- **Run ledger:** the file that lists active coordination runs.
- **Git index:** git's record of the tracked files.
- **Fast-forward:** moving a branch forward to a newer commit without creating a merge commit.
- **Start check:** the check, after an update, that superclaude still loads.
- **Git filter (or gate):** the plan's function that lets only listed git commands run.
- **Interpreter:** the Python program that runs the code.
- **Remote-tracking reference:** git's local record of where a branch stands on the server (`origin/<target>`).

## Findings

<!-- Source: Variant 1 F1 (base; it confirms item T1-F1 of the earlier first-pass card), Variant 2 F2; Change 2 -->
- **F1, Blocking (Safety). The engine lock is not the one the scheduled job takes.**
  - Defect: the engine lock is named after the folder the job scans (`src/superclaude/cli/engine/worker.py:556-562`, `src/superclaude/cli/engine/state.py:127-129`), but the plan locks the path of the Coordinator checkout (the copy of the code being updated) instead (plan line 96).
  - Evidence: the schedule line, as read on 2026-12-25, runs the Coordinator checkout's own program with `--root /home/coder/workspaces/IronClaude`, which is the main checkout. The same arrangement is recorded at `docs/developer-guide/sweep-engine-runbook.md:38`. The requirement for the engine lock is source line 65.
  - Evidence: the tests at plan lines 107 to 109 take the same checkout-derived lock as the updater, so they prove that the two agree with each other, not that the scheduled job is kept out. The list of limits (plan line 45) does not mention this.
  - Consequence: the job keeps starting and running while the update changes its code, and the planned tests still pass.
  - The grade rests on safety, because code changes under a job that may be running. A decision ground would also hold.
  - Correction the plan needs:
    - `branch-update` takes a required option `--engine-root` (the folder the scheduled engine job scans; it must exist; no default), and `fast_forward` takes `engine_root`. The lock is `tick_lock(root_key(<resolved engine root>), state_home)`.
    - The printed answer of `branch-update` gains the key `engine_root`.
    - Tests: the engine-busy case holds the lock of an engine root that is a different folder from the checkout; one case shows that holding the lock keyed on the checkout path itself does not give `engine-busy`; the both-locks-held case uses the engine root's key.
    - The page's "Limits" part says in plain words: the engine lock only stops an update from overlapping a tick that already holds the lock for that folder; a job loads its code before it asks for a lock, so a job that starts during an update can load a mix of old and new files; the state folder (where the lock files are kept) must be the scheduled job's own (the default, unless `--state-home` is given); a job started with `--workspace` takes one lock per project and is not covered. No sentence of the page may say that the locks keep a job out.

<!-- Source: Variant 1 F2 (base; it confirms item T1-F2 of the earlier first-pass card), Variant 2 F1; Change 3 -->
- **F2, Blocking (Decision). The git filter rejects the update call.**
  - Defect: plan line 62 raises an error when the first argument after the fixed options is not one of six git commands. Plan line 96 sends `-c merge.autoStash=false merge ...` through that filter (`-c` sets a git setting for one call), so the first argument is `-c`.
  - Evidence: plan lines 62, 96 and 111. The recording test at plan line 111 (a test that records the git calls made) must describe the same argument layout as the filter and the call.
  - Consequence: every update raises before git runs. A builder must change the filter in a way the plan does not define, and accepting any `-c` setting would open the closed list.
  - Correction the plan needs:
    - No `-c` setting in the update call. The call is `merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>`, passed through the unchanged gate (the six commands and the fixed options stay as they are).
    - The recording test asserts that every `merge` call carries all three options.
    - The case with `merge.autoStash` (git's setting that sets local changes aside and puts them back around a merge) set to true in the clone stays.

<!-- Source: Variant 1 F3 (base; it confirms item T1-F3 of the earlier first-pass card), Variant 2 F3, fault check INV-005; Change 4 -->
- **F3, Blocking (Decision). The start check can test a different copy of superclaude, and tests too little.**
  - Defect: the default check imports `superclaude.cli.main` with the interpreter that runs the command (plan line 96), and nothing ties that interpreter to the updated checkout.
  - Defect: importing `superclaude.cli.main` does not load the engine's modules, which are imported only when a tick runs (`src/superclaude/cli/engine/registry.py:13-31`, `src/superclaude/cli/engine/cli.py:105-110`).
  - Evidence: the injected failing check (plan line 110) and the patched default (plan line 128) prove only that the exit code is handled. No test runs the default check against broken code.
  - Consequence: broken new code can be reported as `"starts": true`, and exit code 6 (the code for "updated but superclaude no longer loads") does not fire.
  - Correction the plan needs:
    - `branch-update` takes the option `--python` (the interpreter of the installed copy that runs the checkout's code; default `<worktree-path>/.venv/bin/python`), and `fast_forward` takes `python`.
    - Before any lock is taken: that interpreter must exist and, run in a new process with the checkout as working folder, must report that the `superclaude` package it finds lies inside the resolved checkout path (found without importing the command line). Otherwise the result is `updated` false with the new reason `start-check-unavailable`, nothing changed and no lock taken.
    - After the update the default check runs that interpreter in a new process with the checkout as working folder, imports `superclaude.cli.main` and calls `superclaude.cli.engine.registry.modules()`, with a time limit of 60 seconds. A non-zero exit or a timeout gives `starts` false.
    - `start_check` stays as a test-only argument of the function: when given it replaces both checks. The command has no option for it.
    - Tests: no interpreter at the default path gives `start-check-unavailable` with the head commit (the commit the checkout is on) unchanged and no lock file created; an interpreter whose `superclaude` lies outside the checkout (the test's own interpreter on a plain clone) gives `start-check-unavailable`; a clone that holds a small stand-in `superclaude` package (with `cli/main.py` and `cli/engine/registry.py` whose `modules()` imports one module) is updated by a commit that makes that one module raise on import, and the result is `updated` true with `starts` false; the same stand-in with a harmless commit gives `starts` true.
    - The page lists the reason `start-check-unavailable` and the option `--python`.

<!-- Source: Variant 1 F4 (base; it confirms item T1-F4 of the earlier first-pass card), fault check INV-002, INV-003, INV-004; Change 5 -->
- **F4, Blocking (Safety). The command's own time limit can kill the update part way and then print nothing.**
  - Defect: every git call has a time limit with no value given (plan line 62), and a timeout during the update exits 3 and prints nothing (plan line 126). The helper the plan copies kills git when its 10 second limit expires (`src/superclaude/cli/sweep/probes.py:474-479`).
  - Evidence: source line 76 and plan lines 45, 62 and 126. The limits text names the leftover git lock but not the mixed files (plan line 45, source line 76). No test covers the case.
  - Consequence: the checkout that scheduled jobs run can be left with a mix of old and new files and a leftover git lock, and the previous commit is not reported.
  - Correction the plan needs:
    - Every git call except the update call has a time limit of 10 seconds; the update call has its own limit of 300 seconds.
    - When the update call times out, the function reads the head commit and returns an answer with the new reason `merge-interrupted`: `updated` is true only if the head commit differs from `from`, `from` and `to` are given (`to` null if the head cannot be read), `starts` is null, and `detail` says that files may be a mix of old and new and that a git lock file may remain. The command prints the line and exits 6. Exit 6 then means: the checkout needs a person, because the branch was updated and superclaude no longer loads, or because the update was interrupted.
    - The page gives eleven reasons (the nine, `start-check-unavailable` and `merge-interrupted`). It promises "nothing changed" for `git-refused` only when git itself refused. Its "Limits" part adds: an interrupted update can leave mixed files; a command that is killed from outside prints nothing and releases both locks while git may still be writing; while an update holds the locks, engine ticks for that folder are skipped and a `sweep ledger --add` call (the command that adds one run to the run ledger) can time out and is then recorded late. Handing the lock to the git process is not built.
    - Tests: a patched gate that raises a timeout at the update call gives the reason `merge-interrupted` with `from` set; the command test prints that line and exits 6.

<!-- Source: Variant 1 F5 (base), Variant 2 F4, fault check INV-010; Change 6 -->
- **F5, Blocking (Decision). The check that status leaves the git index alone cannot show it.**
  - Defect: one occurrence of the word "index" in the test file (`grep -c "index"`, a count of matching lines, plan line 70) cannot prove that every state test has an assertion that the index is unchanged (plan line 83).
  - Defect: no listed case is guaranteed to fail when the protection is removed (plan lines 66 and 70). `git status` rewrites the index mainly when a file's timestamp is stale but its content is unchanged, and no listed test requires that case. This statement about git was reasoned and not run.
  - Evidence: plan lines 66, 70 and 83; source line 62, which says to check that status writes no index.
  - Consequence: the acceptance check can pass without the required proof.
  - Correction the plan needs:
    - One named test changes the modification time of an unchanged tracked file as its last setup step (after every git command of the setup), reads the bytes of the index file (its path asked from git, so a linked worktree, a second checkout that shares one repository, also works), calls `branch_state`, and asserts that the bytes are identical.
    - Then, as a control, the same test runs a plain `git status` itself and asserts that the bytes now differ.
    - The state tests keep their before-and-after comparison of the index bytes.
    - The acceptance criterion names these tests instead of counting the word "index".

<!-- Source: Variant 2 F5 and Variant 1 F10 (grade raised from Medium to Blocking), fault check INV-008; Change 7 -->
- **F6, Blocking (Decision). The "nothing calls it" test is narrower than the boundary it proves.**
  - Defect: plan line 22 says no script, scheduled job, hook (a script run automatically on an event) or other command calls the update, but the test searches only `src/superclaude/` and leaves out the command's own folder (plan line 128).
  - Evidence: the gaps are `scripts/`, `.github/`, the other tracked places outside `src/superclaude/`, and the excluded folder `src/superclaude/cli/coord_standing/`, which holds `decide`, the command the workspace script calls on its schedule (`src/superclaude/cli/coord_standing/commands.py:3-4`). Hooks inside the package are covered by the planned search. See plan lines 22, 128 and 135 and source line 60.
  - Consequence: an automatic caller in one of those places would leave the named acceptance check (plan line 135) passing while the "not switched on" boundary is broken.
  - Correction the plan needs:
    - The test names the places it reads (`src/`, `scripts/`, `plugins/`, `.github/`, `Makefile` and the tracked settings file under `.claude/`).
    - It asserts that each of those places exists and that files were read.
    - It searches them for `branch-update` and `fast_forward(`.
    - Inside `src/superclaude/cli/coord_standing/` it allows only the definition in `branch.py` and, in `commands.py`, the `branch-update` command with exactly one call of `fast_forward(`.

<!-- Source: Variant 1 F6 (base), Variant 2 F6 (consumer-unknown tag); Change 8 -->
- **F7, Medium. Existing page text becomes false and no task corrects it.**
  - Defect: `docs/developer-guide/coordinator-standing-interface.md:9` says the command group writes only its own small state files, while plan line 36 keeps existing text unchanged and the plan adds a command that changes checkout files.
  - Evidence: `docs/user-guide/cli-groups.md:119` says the same, and the exit-code list at line 129 of that file would lack code 6 (plan line 145).
  - Consequence: readers are told these commands cannot change a checkout. No current user of the old sentence was established (consumer-unknown).

<!-- Source: Variant 1 F7; Change 9 -->
- **F8, Medium. The branch is not checked again once the locks are held.**
  - Defect: the branch is checked before the locks are taken (plan line 96), and the second lock can wait up to 10 seconds.
  - Evidence: plan line 96.
  - Consequence: if the session working in that checkout switches branch during the wait, the update moves the other branch whenever it can move forward.

<!-- Source: Variant 1 F8; Change 9 -->
- **F9, Medium. A file deleted locally and not staged has no test.**
  - Defect: as the reviewer understands git, a fast-forward treats a missing file as unchanged and writes the new version. This git behaviour was not run.
  - Evidence: no test case covers it (plan lines 100 to 111). Plan line 41 and source line 64 are about keeping local work.
  - Consequence: the local deletion would likely be undone with no `git-refused` answer.

<!-- Source: Variant 1 F9 as corrected by the orchestrator fact check in debate-transcript.md; overrides the advocates' final agreement; Change 10 -->
- **F10, Medium. The run-ledger lock sentence is wrong for the job that runs Coordinator code, and the lock is held longer than needed.**
  - Defect: the schedule, as read by the orchestrator (the session running this review) on 2026-12-25, has two run-ledger lines, and the lines are rewritten when the machine boots. The rebuild line runs a separate install. The line that runs the Coordinator checkout's own program is `sweep ledger --add <run id>`, which holds the lock for its whole read and write (`src/superclaude/cli/sweep/ledger.py:697-719`), while only the rebuild locks just its final write (`src/superclaude/cli/sweep/ledger.py:802-813`).
  - Evidence: so the sentence the plan puts in the page (plan line 45) is true of the rebuild and untrue of the job that runs Coordinator code. The schedule's own outer lock is another file (`/home/coder/.aidev/run-ledger.lock`), which the plan does not take.
  - Consequence: the page would carry an untrue sentence. Also, the update holds the ledger lock through the start check (plan line 96), so an `--add` call can time out after 10 seconds and is then recorded late, not lost (`src/superclaude/hooks/scripts/run-ledger-record.sh:14-17`).

<!-- Source: Variant 1 F11 (base; it confirms item T1-F7 of the earlier first-pass card), fault check INV-011; Change 9 -->
- **F11, Medium. The fetch sentence is too narrow.**
  - Defect: plan lines 42 and 64 say a fetch (downloading from the server) updates only the remote-tracking reference. It also writes `FETCH_HEAD` (git's note of what was last fetched) and new objects (the downloaded data).
  - Evidence: plan lines 42 and 64. In addition, a clone whose fetch setting does not cover the target branch would leave `origin/<target>` old (not run).
  - Consequence: the untrue sentence would go into the page.

<!-- Source: Variant 1 F12; Change 9 -->
- **F12, Medium. A fetch that times out has two outcomes.**
  - Defect: plan line 64 reports a failed fetch with the reason `fetch-failed`, while plan line 126 sends any git timeout to exit 3 with no answer printed.
  - Evidence: plan lines 64 and 126.
  - Consequence: a builder has to guess which outcome is meant.

<!-- Source: Variant 1 F13; Change 9 -->
- **F13, Note. "No absolute path" against the required install path.**
  - Defect: plan line 36 says the section adds no absolute path (a path starting from the root of the file system), but plan line 38 requires the absolute install path in the call lines.
  - Evidence: plan lines 36 and 38.
  - Consequence: form only; the existing page test allows that one path.

<!-- Source: Variant 1 "Checked and found sound" plus four items of Variant 2 (its ledger item removed); Change 11 -->
## Checked and found sound

- There is no default target branch and no merge commit anywhere, and the two owner questions are left open (plan lines 23-25 and 96).
- Partial delivery is stated plainly (plan line 21).
- The behind/ahead count reads the right way round (plan line 64).
- Both lock calls match the real function signatures. A lock held by a test in the same process will conflict as the tests expect.
- The branch name constant exists (`src/superclaude/cli/asks/decision_store.py:57`).
- No file under `src/`, `scripts/`, `tests/` or `docs/` contains `branch-status`, `branch-update` or `fast_forward(` today.
- The existing test that bans `subprocess` (starting other programs) in `commands.py` is compatible, because the git and start-check calls live in `branch.py`.
- The test that lists where processes are started scans only the engine, sweep, asks and watcher folders, not this one.
- The new page section does not break the existing test that splits the page into sections.
- The requirement rows that the coverage table marked unmapped by word overlap (INF-005, 006, 007, 009, 022 and 026, its numbers for requirements inferred from the source) are honoured in meaning. INF-026 has the timeout exception described in F4.
- Delivering the command only is expressly permitted. The plan names the separate dependency on the workspace script and does not claim that workspace automation is complete (plan line 21, source line 59).
- The local-work cases are concrete: unrelated modified files, overlapping modified files, untracked files, ignored files, automatic stashing (setting local changes aside) and diverged history are tested separately (plan lines 100 to 118). Running them successfully depends on fixing F2.
- The unanswered questions are not silently resolved: the plan requires an explicit target, excludes merge commits and keeps use on the real checkout outside execution (plan lines 19 to 26 and 46-47).
- The user-guide task has a real planned test, not an empty test-name filter (plan lines 147 to 150).

<!-- Source: Variant 2 deviation table, rebuilt for F1 to F13; Change 11 -->
## Deviations

"Drift" means a departure of the plan from its source.

| id | class | location | what diverged | grade |
|---|---|---|---|---|
| F1 | Drift | Plan line 96 | The update takes a different engine lock from the scheduled job. | Blocking |
| F2 | Drift | Plan lines 62 and 96 | The update call cannot pass its own git filter. | Blocking |
| F3 | Drift | Plan line 96 | The start check is not tied to the updated code and loads too little. | Blocking |
| F4 | Drift | Plan lines 62 and 126 | A time limit can stop the update part way with no answer. | Blocking |
| F5 | Drift | Plan lines 66, 70 and 83 | The check can pass without proving that the index is left alone. | Blocking |
| F6 | Drift | Plan line 128 | The caller search misses places the boundary covers. | Blocking |
| F7 | Drift | Plan lines 36 and 145 | Page and user-guide text becomes false. | Medium |
| F8 | Drift | Plan line 96 | The branch is not checked again after the locks are taken. | Medium |
| F9 | Drift | Plan lines 100 to 111 | No test for an unstaged local deletion. | Medium |
| F10 | Drift | Plan line 45 | The ledger-lock sentence is wrong for the job running this code. | Medium |
| F11 | Drift | Plan lines 42 and 64 | The description of what a fetch writes is too narrow. | Medium |
| F12 | Drift | Plan lines 64 and 126 | A fetch timeout has two different outcomes. | Medium |
| F13 | Drift | Plan lines 36 and 38 | A "no absolute path" rule beside a required absolute path. | Note |

<!-- Source: Variant 2 "Adherence summary" with updated counts; Change 11 -->
## Adherence summary

- Coverage reviewed: all 3 formal requirement rows and all 34 supplied inferred rows, plus the acceptance lists of the six tasks.
- The two workspace-wide criteria remain explicitly partial, as the replacement specification permits.
- The criterion on keeping local work has substantive planned cases, not an observed test pass.
- Findings by class: 0 authorized expansion, 0 necessary deviation, 13 drift, 0 regression.
- Completed-work adherence is not scored before execution: there is no implementation change and no test result to score.

<!-- Source: fault check (invariant-probe.md), mapped to the corrections; Change 11 -->
## Design inputs from the fault check

The fault check looked for faults in the obvious repair of the defects. "Status" is what it recorded before the corrections above were written.

| id | subject | status | answered by the correction or text of |
|---|---|---|---|
| INV-001 | Jobs load their code before taking any lock. | UNADDRESSED (HIGH) | F1 |
| INV-002 | An interrupted update has no place in the printed answers. | UNADDRESSED (HIGH) | F4 |
| INV-003 | An update that hangs holds both locks and stops other work. | UNADDRESSED (HIGH) | F4 |
| INV-004 | A command killed from outside prints nothing and releases the locks. | UNADDRESSED (HIGH) | F4 |
| INV-005 | The start check does not load the engine's modules. | UNADDRESSED (HIGH) | F3 |
| INV-006 | The checkout may have no usable interpreter. | UNADDRESSED (HIGH) | F3 |
| INV-007 | A wrong folder or state folder locks an unused lock. | UNADDRESSED (HIGH) | F1 |
| INV-008 | A wider caller search can still miss callers or pass on a missing folder. | UNADDRESSED (HIGH) | F6 |
| INV-009 | The recording test cannot see a setting the gate adds. | UNADDRESSED (MEDIUM) | F2 |
| INV-010 | The index test needs a control and the index path from git. | UNADDRESSED (MEDIUM) | F5 |
| INV-011 | A fetch may not refresh `origin/<target>`. | UNADDRESSED (MEDIUM) | F11 |
| INV-012 | Taking two locks could deadlock (each side waiting for the other). | ADDRESSED (LOW) | No finding needed |

<!-- Source: Variant 1 and Variant 2 notes, orchestrator fact check; Change 11 -->
## Not checked

- Neither reviewer ran anything.
- Statements about how git behaves are reasoned, not tested.
- The live schedule was read once, read-only, by the orchestrator (2026-12-25, 04:03 UTC).

<!-- Source: Variant 1 findings block (base), Variant 2 findings block; Change 12 -->
## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"The update locks the Coordinator checkout's engine key, but the scheduled engine job locks the main checkout while running Coordinator code, so the two never exclude each other and the planned tests still pass.","refs":["REQ-1368001","INF-008","INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":107,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":65,"line_end":65}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The git filter rejects any first argument outside six commands, but the update call starts with -c merge.autoStash=false, so every update raises before git runs.","refs":["REQ-1368003","INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":111,"line_end":111}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The start check uses the Python that runs the command, not one tied to the updated checkout, and loads too little, so broken new code can report starts true.","refs":["INF-008","INF-019","INF-024"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":110,"line_end":110},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":128},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":75,"line_end":75}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"A git time limit can kill the update part way, leaving mixed files and a git lock, and the command then exits 3 without printing the previous commit. No test covers it.","refs":["INF-026","INF-027"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":45,"line_end":45},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":76,"line_end":76}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"One occurrence of the word index cannot prove a check in every state test, and no listed case is guaranteed to fail when the protection against writing the git index is removed.","refs":["INF-016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":66,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":83,"line_end":83},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":62,"line_end":62}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The nothing-calls-it test misses scripts/, .github/, other places outside src/superclaude/ and the excluded coord_standing folder, so a forbidden caller could pass.","refs":["INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":128},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":135,"line_end":135},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":60,"line_end":60}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Page text saying the command group writes only its own state files, and the user guide's exit-code list without 6, become false and no task corrects them. Consumer unknown.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":36},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":145,"line_end":145}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"The branch is checked before the locks and not again once they are held, so a branch switch during the wait lets the update move a branch other than Coordinator.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"An unstaged local deletion of a file the update changes is likely restored by git without refusal (not run); no test case covers it.","refs":["REQ-1368003","INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":41,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":100,"line_end":111}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The planned ledger-lock sentence is untrue of the --add job that runs Coordinator code, and holding that lock through the start check can make an --add call time out and record late.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The page is told a fetch updates only the remote-tracking reference, but it also writes FETCH_HEAD and new objects, and a narrow fetch setting can leave origin/<target> old (not run).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":42,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"A timed-out fetch is reported as fetch-failed under one plan line, but another sends any git timeout to exit 3 with no answer.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The plan says the new page section adds no absolute path, yet requires call lines with the absolute install path.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":38}]}
```

merged_from: variant-1-original (base), variant-2-original
