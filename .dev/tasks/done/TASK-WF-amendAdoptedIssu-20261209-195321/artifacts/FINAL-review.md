# Managed FINAL review (archive gate) — TASK-WF-amendAdoptedIssu-20261209-195321

Result: **pass**

Reviewer: one fresh subagent for this archive attempt. Do not trust the implementer's report: every mark below comes from current files and the package's `./artifacts/` machine logs, not from the ledger or the per-task QA files.

Rubric read: `~/.claude/skills/sc-implement-protocol/refs/qa.md` (Severity model; FINAL derived test; Managed FINAL review) and `refs/managed-workspace.md` (Completion: fresh FINAL, then archive).

Inputs read in full or at the cited ranges:
- Plan `TASK-WF-amendAdoptedIssu-20261209-195321.md` (1-49), `source.md` (1), ledger `progress.md` (1-6).
- Helper state `.dev/issues/1162/adoption-20261209-1953/archive-state-before.json:1` (state `2bde8447…3e03`; four delivery files) and the current contents of those four files.
- `artifacts/retries/T1/` (`q0-head`, `prompt-1-1.md`) and `artifacts/retries/T2/` (`q0-head`, `prompt-1-1.md`). No `review-*`, `repair-*`, `probe-*` or `notes.md` file exists in either folder, and there is no `artifacts/superseded-prompts/` folder.
- Evidence: `shared-before.log`, `shared-before/invocation.json`, `shared-after.log`, `shared-after/{exit,saved-reference-inventory}.json`, `shared-checks.log`, `shared-guards/invocation.json`, `run_focused.py`, `preserve.py`, `sweepfile-investigation.md`, `sweepfile-experiments.log`, `sweepfile-experiments/{controlled-lock,runtime-reachability}.json`, `validation/{launch.sh,run_checks.py,inspect.log,full.log,lint.log,verify-sync.log,serial-exits.txt,preservation.log,suite-evidence-check.log,acceptance-evidence.json,test-report.md}`, `after-full-preservation-result.json`, `before-full-preservation-state.json`, `qa-T1.md`, `qa-T2.md`.
- The original observer failure in `.dev/issues/1162/own-environment-verification-20261208-2124/full-verification/full.log:34826-34852`, plus the live sources `src/superclaude/cli/observe/sweepfile.py`, `src/superclaude/cli/reflect/ensemble.py` and `tests/swarm/test_resume_context.py`.

Codegraph run state: `index_state: fresh`, `checked_at: 2026-12-09T20:11:29Z`, `worktree_root`/`projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162`. I did not call codegraph, because native Read/Grep was enough. I found the production callers by grepping `reduce_wave3(` across `src/`.

No accepted-gap Ruling exists in the ledger (`progress.md:1-6`), so no accepted gap is judged here. Under the current coordinator instruction this review only validates: it publishes nothing and repairs nothing.

## Per-task AC marks (end state)

### T1 — Move ordinary reference capture into reduce_wave3

- **T1.AC1 met.** `src/superclaude/cli/swarm/reduce.py:644-660` is the only capture code. It runs only when `artifacts is None`, `output_dir` is set and emission is on. It resolves the root once (`:649`), calls `confine_path` before `is_file()` (`:657-658`) and stores the resolved absolute string for each regular file. Missing files and directories leave their fields empty independently, and `done_sentinel` is never set. Grep finds no `_saved_artifacts`, no `artifacts=` and no `Artifacts` import in `src/superclaude/cli/swarm/commands.py`. The two call sites at `commands.py:2245-2260` and `:3002-3017` pass no bundle. The third caller, `src/superclaude/cli/reflect/ensemble.py:404-419`, now gets the shared capture. The four filenames match the existing conventions (`commands.py:91,131-132`; `preflight.py:1504`), and the fresh path's `state_output_dir` is the manifest's directory (`commands.py:1907-1908`), so the manifest reference is equivalent. Neither the models nor `state.py` are in the changed set (`after-full-preservation-result.json:13-18`). The tests are `tests/swarm/test_reduce.py:510-534`, a matrix of 6 unavailable cases × 3 modes × relative and absolute roots, and they pass (`shared-after.log:11-46`).
- **T1.AC2 met.** `reduce.py:716` passes an explicit bundle through unchanged, and the capture is gated at `:646`. `tests/swarm/test_reduce.py:564-593` patches `state.confine_path` so that any probe raises, plants present siblings and an escaping manifest symlink, and then asserts object identity, the caller-chosen empty fields, `Artifacts()` defaults for the no-output and no-emission cases, and that no contract or merge file is written. The test passes (`shared-after.log:55-57`), and the saved contract shows the passthrough values (`shared-after/saved-reference-inventory.json:22-31`).
- **T1.AC3 met.**
  - The test is `tests/cli/reflect/test_ensemble_stub_integration.py:177-217`. It runs the real `run_tier2_ensemble` through `_run`/`_distinct_stub` with the `_const_score` seam (`:46-63`, `:111-125`) and patches `ClaudeProcess` to fail if it is ever called (`:198-202`). It asserts the status, the I1 diversity signals, the label and handoff command, each per-field reference, that files are neither invented nor rewritten, that `done_sentinel` is empty and that `done.json` exists.
  - The pre-correction failure is recorded: `shared-before.log:451` (45 failed, 4 passed), including the reflect case at `:318-323` ('' where the real saved `manifest.json` path was expected) and the escape cases at `:440-447` (DID NOT RAISE).
  - The post-correction success is `shared-after.log:68` (49 passed) and `shared-after/exit.json:1` (`pytest_exit` 0).
  - Commands and provenance: `shared-before/invocation.json:12-24` and `run_focused.py:11-42`. The saved YAMLs are under each `tmp/`, and the per-field inventories are at `shared-after/saved-reference-inventory.json:2-21`.
- **T1.AC4 met.**
  - Guards: `shared-checks.log:463` (440 passed, 4 skipped; the 4 skips are the existing matrix rows at `:366-371`).
  - Escaping partial resume: `test_partial_resume_log_confinement_at_capture[escape]` PASSED (`shared-checks.log:219`). Its body (`tests/swarm/test_resume_context.py:889-894`) asserts `OutputConfinementError`, unchanged prior contract bytes, the `dispatching` state and no `done.json`.
  - No merge write before the exception: `tests/swarm/test_reduce.py:537-561` asserts that the merge callable is never called and that the prior contract and `merged.md` bytes are unchanged, with and without resume. The capture runs before `regenerate_merge_on_resume` (`reduce.py:678`).
  - Checksum widths: the 12-character check is at `test_resume_context.py:172` (`shared-checks.log:142`) and the 64-character check is at `:727` (`shared-checks.log:168-175`).
  - Old evidence: `prior_evidence` is true in `after-full-preservation-result.json:6`.

### T2 — Establish sweepfile failure relevance and current validation state

- **T2.AC1 met.**
  - Original failure: `.dev/issues/1162/own-environment-verification-20261208-2124/full-verification/full.log:34830` holds exactly three `('UNAVAILABLE', 'busy', 0)` tuples, raised at `tests/observe/test_sweepfile.py:365`.
  - Mechanism checked in live source: `src/superclaude/cli/observe/sweepfile.py:36` sets `LOCK_WAIT_S=0.5`, `:140-155` polls a non-blocking shared lock every 50 ms until the deadline, and `:176-177` returns `busy`.
  - Investigation: `sweepfile-investigation.md:6,9,15` separates the verified return path from the unmeasured original scheduling (cause `UNDETERMINED`; `:15,31`) and applies no flaky label.
  - Deliberate lock control: `sweepfile-experiments/controlled-lock.json:20-38` gives OK/1 without a lock, UNAVAILABLE/busy/0 at 0.5019 s with the lock held, and OK/1 after release, with the saved bytes unchanged. The file records its own limit at `:38`.
  - Source equality with HEAD for the three observer and sweep paths: `controlled-lock.json:3-18`.
  - One replay: `sweepfile-experiments.log:12,21-22` (1 passed, exit 0, `REDUCER_CALLS: 0`) and `runtime-reachability.json:2-5`, which states that it proves nothing about the original causality.
  - No observer repair and no waiver (`sweepfile-investigation.md:24-28`).
- **T2.AC2 met.**
  - The before snapshot was recorded first (`before-full-preservation-state.json:2-3`, holding HEAD, branch, logical index, prior evidence, fixtures and generated copies), and after the run every check is true (`after-full-preservation-result.json:2-12`). The tracked changes are only the four allowed paths (`:13-18`).
  - The raw index bytes differ, and the file records this honestly without claiming a cause (`:19-20`).
  - Identity checks: interpreter, pytest/pytest-cov/coverage, package, plugin, resources and editable `direct_url` all resolve to this checkout's `.venv` (`validation/inspect.log:1`; `validation/full.log:1`). `validation/run_checks.py:21-55` asserts these, and `validation/launch.sh:5-14` runs isolated with `-I -B`, offline, `--no-project` and no `PYTHONPATH`.
  - Prior `.dev/issues/1162` evidence, including `result.md`, is hashed through `preserve.py:27-30` and is unchanged (`after-full-preservation-result.json:6`).
- **T2.AC3 met.**
  - Current full run: `validation/full.log:35076` (34675 passed, 82 skipped, 2 xfailed). The provenance at `full.log:35077` shows `exit_code` 0 and `normal_completion` true, and `validation/serial-exits.txt:1-4` records exit 0 for full, lint, verify-sync and preservation.
  - Identity, authorization and coverage: `validation/suite-evidence-check.log:2-46` reports 34758 selected nodes and 34759 JUnit cases, with no missing, extra or disagreeing identities, the authorization skips 8/12/1/14, and 73.96% coverage from this checkout only. `validation/acceptance-evidence.json:2-9,61` shows that every exclusion was actually skipped, no previous node was removed and 49 nodes were added.
  - Make: `validation/lint.log:155-162` (5 existing warnings left visible, "All checks passed!", exit 0) and `validation/verify-sync.log:206-207` (in sync, exit 0).
  - The old FAIL stays history (`validation/test-report.md:37`; `sweepfile-investigation.md:18,25`).
  - Publication is not authorized (`validation/test-report.md:12,47`).

## Distinctions the coordinator asked for

- **Current result:** green. The replay (`sweepfile-experiments.log:12`) and the one full run (`validation/full.log:17720`) both pass `test_readers_never_accept_a_half_rewritten_file`.
- **Old result:** the FAIL at `own-environment-verification-20261208-2124/full-verification/full.log:34830` is unchanged history. No artifact relabels it.
- **Original scheduling:** unknown. The artifacts do not support a causal claim or a flaky label, and none is made.
- **Reachability:** the profile shows zero `reduce_wave3` calls (`runtime-reachability.json:3`). For `commands.py` the evidence is the lack of a swarm import in the observer and sweep modules; transitive imports were not traced. This leaves the reachability conclusion an observation for that one attempt, which the artifact itself states (`runtime-reachability.json:5`).

## Saved-prompt comparison (FINAL derived test)

I compared both prompts, after the start-sha header and outside the seven slots, with the closed template in `refs/qa.md:321-352`:

- `artifacts/retries/T1/prompt-1-1.md`: line 1 is the T1 start sha (`ac2f5e01…`, matching `progress.md:3`). Lines 2-4, 319-321 and 322-342 match the template byte for byte. The only differences are blank lines at `:20` and `:318`, which is whitespace-only drift and is noted below.
- `artifacts/retries/T2/prompt-1-1.md`: line 1 is the T2 start sha (`090d5aea…`, matching `progress.md:5`). Lines 2-4, 51029-51031 and 51032-51052 match the template byte for byte. The only differences are blank lines at `:21` and `:51028`, which is also whitespace-only and noted below.
- No criterion line is changed, added, removed or reordered, so neither prompt is a template difference that would make the result `issues`.

## Findings (all checklist answers `no`; none blocking)

F9.1 sev=note trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/retries/T1/prompt-1-1.md:20 anchor=artifacts/retries/T1/prompt-1-1.md:318 chk=n,n,n,n family=prompt-blank-lines fix=none: Both saved prompts have extra blank lines (T1 at :20 and :318; T2 at :21 and :51028). This is whitespace-only drift, so the FINAL derived test records it as `noted`.

F9.2 sev=note trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/retries/T1/prompt-1-1.md:22 anchor=artifacts/retries/T1/prompt-1-1.md:29 chk=n,n,n,n family=slot-extra-text fix=keep {diff} slot content to the Q3 diff plus the Codegraph block: The `{diff}` slot of both prompts adds producer text: a diff-file pointer, a "read current delivery files and evidence" sentence and an output-file instruction (T1 :22; T2 :23). It also points at `impact/T1/impact.md`, which does not exist under `artifacts/` (T1 :29; T2 :30). This text sits inside a slot, and every criterion line outside the slots is unchanged, so it does not change what the reviewer checks.

F9.3 sev=minor trigger=none ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/shared-before.log:319 anchor=tests/cli/reflect/test_ensemble_stub_integration.py:211 chk=n,n,n,n family=witness-revision fix=state in test-report that the before run used the pre-format test text: The negative reflect witness ran an earlier text of the ensemble test: the log reports the failing assertion at `:207`, but the current assertion is at `:211`. This matches the "focused test formatting" that `validation/test-report.md:42` admits to. The `test_reduce.py` line numbers in the before log (`:551`) match the current file. The failure is the same ('' where the real manifest path was expected), so the negative result holds. However, "Identical … witnesses" at `validation/test-report.md:18` is true only at the level of node IDs, not file bytes.

F9.4 sev=minor trigger=none ac=T1.AC4 at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/shared-checks.log:1 anchor=artifacts/shared-guards/invocation.json:12-28 chk=n,n,n,n family=evidence-location fix=add the invocation line to shared-checks.log or name shared-guards/invocation.json in it: The AC asks for "focused commands … under ./artifacts/shared-checks.log". The log has the outcomes (`:463`) and a junit pointer to `shared-guards/` (`:462`), but the command itself is in the sibling file `shared-guards/invocation.json:12-28`. The two checksum-width assertions are shown by passing test IDs (`:142`, `:168-175`), with the assertion text in `tests/swarm/test_resume_context.py:172,727`. I verified both claims true, so this is a mismatched evidence entry, which the rubric grades as minor.

F9.5 sev=note trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/progress.md:6 anchor=progress.md:6 chk=n,n,n,n family=ledger-paths fix=use repo-relative canonical paths in files=: The T2 `files=` field uses `./artifacts/...` paths, not the repo-relative canonical delivery paths, so the helper's `--print-state` lists only T1's four files (`archive-state-before.json:1`). Every file T2 names exists, and the rubric itself says the state digest does not cover `./artifacts/*`. This review read them directly.

F9.6 sev=note trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/qa-T1.md:29 anchor=artifacts/qa-T2.md:4 chk=n,n,n,n family=reviewer-process fix=none: Both per-task reviewers say they ran one read-only `ls` through Bash against the brief's instruction. Neither says it changed anything, and nothing in the preservation results shows a change.

## Constraint checks

- Product and test edits are limited to the allowed four paths (`after-full-preservation-result.json:13-18`). The observer and sweep source and test match HEAD (`sweepfile-experiments/controlled-lock.json:3-18`).
- Old evidence, the done package, the archive package and the troubleshoot run are unchanged (`after-full-preservation-result.json:6`; `preserve.py:27-30`).
- No live, paid, tmux or golden execution ran (`acceptance-evidence.json:2-8`; `validation/launch.sh:9`). The run used only this issue's own environment (`validation/run_checks.py:39-55`).
- The ordering result, then terminal state, then optional marker is unchanged at `commands.py:2245-2274` and `:3002-3030`.
- Neither task's latest `complete` line cites a log that shows a failure at its outcome line (`shared-checks.log:463`; `validation/full.log:35076`; `validation/serial-exits.txt:1-4`).

## Verdict

`pass`. Every AC of T1 and T2 is met at the end state with `path:line` evidence. All findings answer `no` to all four checklist questions (2 minor, 4 notes). No plan constraint is broken, and no saved prompt differs from the template outside its slots except in blank lines. This FINAL pass is not a commit, PR, merge, release, publication or human approval.
