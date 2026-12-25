review: 3 of 4

## In plain words

Background: This is the re-review of the repaired plan for issue 1368 (keep the Coordinator branch up to date with master in every workspace). One independent, read-only reviewer compared the repaired plan with the plan before the repair and re-checked the six blocking findings of the review before.
What each answer does: No answer needed. All six blocking findings are resolved; the medium findings get one repair pass and one final review.
Risks: The reviewer ran nothing. Every statement about how git and Python behave is reasoned, not tested.

Candidate: `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-042104/TASK-WF-regenerateSource-20261225-042104.md` (sha256 32c8322eaaa51dfd6b62e6dc00c2d17a4d098cd917aeef32601b40f1d8e9f522). Baseline: `.dev/tasks/archive/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md`. Prior report: `.dev/reflect/pre-regenerateSource-20261225033401/REPORT.md`. Reviewer: agent type `reflect-reviewer`; its text is recorded below as returned.

## Evidence block

Source: the output of `diff -w` of baseline and candidate, run by the coordinator. Long lines are cut to the changed phrases, quoted exactly; `...` marks cuts.

**BEFORE (baseline)**
```
< slug: TASK-WF-regenerateSource-20261225-032917
< ... and `--state-home` and `--ledger` for `branch-update`;
< ... adds (`updated`, `reason`, `from`, `to`, `starts`);
< ... `ledger-busy`, `git-refused`), each with its meaning
< ... reported as `git-refused` with nothing changed;
< ... holds the engine tick lock and the run-ledger lock while it does
< ... 6 the branch was updated but superclaude no longer loads
< ... a merge that is killed part way can leave a leftover git lock
< ... each of the nine reasons
< ... in the environment and a timeout, and raises
< ... The index-preservation assertion is present in every state test
< ... the nine reasons of Task 1
< ... `tick_lock(root_key(<resolved worktree path>), state_home)`
< ... `git -c merge.autoStash=false merge --ff-only --no-overwrite-ignore origin/<target>`
< ... by default the running Python interpreter importing `superclaude.cli.main`
< ... pass `state_home` and `ledger` under `tmp_path`. Cases:
< - the engine lock is held by the test: reason `engine-busy`, nothing changed;
< ... taking the tick lock raises `TickBusy`
< ... every `merge` call carries `--ff-only` and `--no-overwrite-ignore`.
< ... exits 0 for every result except one
< ... any other exception, a git timeout included
< ... no file under `src/superclaude/` outside `src/superclaude/cli/coord_standing/`
```

**AFTER (candidate)**
```
> slug: TASK-WF-regenerateSource-20261225-042104
> ... which also requires `--engine-root` (F1: the folder the scheduled engine job scans; no default) and takes `--python`
> ... `to`, `starts`, and `engine_root` (F1))
> ... `start-check-unavailable` (F3), `merge-interrupted` (F4)), each with its meaning
> ... (that is promised only when git itself refused) (F4)
> ... holds the engine tick lock of the `--engine-root` folder (F1) and the run-ledger lock
> ... 6 the checkout needs a person
> ... an interrupted update can leave mixed files and a leftover git lock
> ... each of the eleven reasons (F4)
> ... 10 seconds for every git call except `merge`, the update call, which has its own limit of 300 seconds
> ... `test_status_leaves_the_index_bytes_unchanged`, with its plain `git status` control
> ... (the eleven reasons of Task 1, F4) ... the argument `engine_root` has no default
> ... `tick_lock(root_key(<resolved engine root>), state_home)`
> ... `git merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>`
> ... reason `start-check-unavailable`, with nothing changed and no lock taken (F3)
> ... returns reason `merge-interrupted`
> ... with a time limit of 60 seconds
> Each also passes an `engine_root` folder under `tmp_path` that is not the checkout (F1)
> ... the engine lock of an engine root that is a different folder from the checkout is held by the test (F1)
> ... this does not give `engine-busy` (F1)
> ... taking the tick lock keyed on the engine root (F1) raises `TickBusy`
> ... no interpreter at the default path, with no `start_check` (F3)
> ... a `python` whose `superclaude` lies outside the checkout, with no `start_check` (F3)
> ... a clone holding a small stand-in `superclaude` package
> ... a patched git gate that raises `subprocess.TimeoutExpired` at the update call (F4)
> ... and also `--no-autostash` (F2)
> ... `--engine-root` (required, no default; the folder the scheduled engine job scans
> ... and reason `merge-interrupted` (F4), each exit `EXIT_BROKEN` after printing the line
> ... a git timeout outside the update call included (F4)
> ... searches them for `branch-update` and `fast_forward(`
> ... it allows only the definition in `branch.py`
```

Self-check: the reviewer searched the quoted fragments in the matching file and all were found. No roles were swapped.

## Prior blocking findings

| id | What the defect was | Status | AFTER text that decides it |
|---|---|---|---|
| F1 | The update locked the wrong folder, so it never excluded the scheduled engine job. | resolved | "`tick_lock(root_key(<resolved engine root>), state_home)`", a required `--engine-root`, and tests using a folder that is not the checkout. This matches `src/superclaude/cli/engine/worker.py:556-562`. The page text states what the lock does not cover. |
| F2 | The update call started with a `-c` setting, which the git command filter rejects. | resolved | "`git merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>` ... with no `-c` setting of this call's own". The test requires all three options. |
| F3 | The "does superclaude still start" check used an unrelated Python and loaded only part of the engine. | resolved | A `--python` that must find `superclaude` inside the checkout, checked before any lock; then `superclaude.cli.main` plus `registry.modules()` with a 60 second limit. `src/superclaude/cli/engine/registry.py:23-31` does import all three engine modules. |
| F4 | A time limit could kill the update part way, and the command then printed nothing. | resolved | A 300 second limit for the update call, a printed `merge-interrupted` answer, exit 6, a test for each, and matching page text. |
| F5 | The check for "status leaves the git index alone" was only a word count. | resolved | The named test changes a file's modification time, compares the index bytes, and uses a plain `git status` as the control. |
| F6 | The "nothing calls the update" test searched too little. | resolved | It names every place searched, requires each to exist, and allows only the definition and one command call. No existing text under `src/` would make it fail, and neither `Makefile` nor the tracked settings file contains `branch-update`. |

The new options, the eleven reasons, the exit codes and the time limits agree across the page text, the function, the command, the tests and the acceptance criteria. The lock calls and their keys match the real signatures of `tick_lock`, `root_key` and the run-ledger `locked`. The plan stays inside its limits: nothing is switched on, there is no merge commit, there is no default target, and no run touches the real Coordinator checkout.

## New findings

No blocking finding. The four below are all Medium: real, but no named decision, deliverable or safety boundary depends on them.

**R3-1. No test drives a real time limit through the git command function.** Medium, origin=changed.
- Quoted: "a patched git gate that raises `subprocess.TimeoutExpired` at the update call (F4)".
- The plan also says that function is "Modelled on `_git`", and the real `_git` (`src/superclaude/cli/sweep/probes.py:478-479`) turns a timeout into its own error type.
- If the builder copies that habit and the update function catches only `TimeoutExpired`, the patched test passes while a real timeout exits 3 and prints nothing.
- Fix: say that the function lets `TimeoutExpired` pass through, or patch `subprocess.run` in the test.

**R3-2. A git process that fails without refusing is reported as a refusal.** Medium, origin=changed.
- Quoted: "When git exits non-zero it returns `updated` false with reason `git-refused`".
- The page now promises "nothing changed" only "when git itself refused".
- If something else kills git (for example, the machine runs out of memory), the answer is still `git-refused`, exit 0, with `to` set equal to `from` without reading the current commit.
- Fix: treat a signal-killed git like `merge-interrupted`.

**R3-3. The new interpreter check before the locks has no time limit.** Medium, origin=changed.
- Quoted: "before any lock is taken, the interpreter `python` (default `<worktree-path>/.venv/bin/python`) must exist".
- A hung interpreter hangs the command. No lock is held at that point.
- Fix: give it the same 60 seconds as the later check.

**R3-4. An installed copy inside the checkout's environment folder would pass the check.** Medium, origin=changed.
- Quoted: "must report that the `superclaude` package it finds (found without importing the command line) lies inside the resolved checkout path".
- A non-editable install (a copy, not a link to the source) under `.venv/lib/.../site-packages` is also inside that path. The later check would then load the old copy and report that the new code starts.
- The usual install links to the source, as this worktree's does, so this needs an unusual setup.
- Fix: also require the package to be outside `site-packages`.

## Follow-up candidates

- R3-1 to R3-4 above.
- An earlier Medium finding is slightly worse: the branch is checked before the locks and not again afterwards. The new interpreter check runs in between, which widens that gap.
- An earlier Medium finding about a slow fetch having two different outcomes is now easier to hit, because the fetch has a stated 10 second limit. Not regraded.

## Coverage

- **Read:** the supplied diff, the prior report, the candidate, `source.md` and the revision log.
- **Source checked:** `schedule.py`, `state.py`, `registry.py`, the tick function in `worker.py`, the run-ledger lock in `ledger.py`, `_git` in `probes.py`, `coord_standing/commands.py`, the interface document test, and the editable install file in `.venv`.
- **Not read:** the interface page itself, the user guide, and the baseline beyond searches for quoted text.
- **Not run:** nothing. All statements about how git and Python behave are reasoned, not tested.
- **Held back:** nothing critical or major was deferred, demoted or withdrawn.

Coverage line: scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
{"prior": "F6", "status": "resolved"}
{"id": "R3-1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a patched git gate that raises `subprocess.TimeoutExpired` at the update call (F4)", "anchor2": "Modelled on `_git` in `src/superclaude/cli/sweep/probes.py`, it builds the argument list", "refs": [], "claim": "A git command function that converts timeouts into its own error, as `_git` does, could pass the patched test while a real timeout prints nothing."}
{"id": "R3-2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "When git exits non-zero it returns `updated` false with reason `git-refused`", "anchor2": "(that is promised only when git itself refused)", "refs": ["REQ-1368003"], "claim": "A git process killed by something else is reported as a refusal with exit 0, although files may have changed."}
{"id": "R3-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "before any lock is taken, the interpreter `python` (default `<worktree-path>/.venv/bin/python`) must exist", "refs": [], "claim": "The interpreter check before the locks has no time limit, so a hung interpreter hangs the command."}
{"id": "R3-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "must report that the `superclaude` package it finds (found without importing the command line) lies inside the resolved checkout path", "refs": [], "claim": "A non-editable copy under the checkout's `.venv` passes the check, so the start check would load old code and report that the new code starts."}
```
