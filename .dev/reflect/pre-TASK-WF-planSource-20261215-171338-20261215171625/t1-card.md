# T1 reflection card (UC-1, pre-execution) for plan TASK-WF-planSource-20261215-171338

Spec: .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md
Author: orchestrator (inline Tier 1 pass; Tier 2 is forced by structure, see Routing). This plan replaces TASK-WF-planSource-20261215-162652 (reflect run pre-TASK-WF-planSource-20261215-162652-20261215163331, 3 blocking findings) and was built from a source that adds the owner's restart-the-agents answer and the findings F1 to F10 of that run.

## Coverage summary (Step 1B.0, deterministic; matrix at artifacts/coverage-matrix.json)

- Parsed requirements: 5 (REQ-1399001 to REQ-1399005), all matched by exact `Covers:` lines. `coverage_pct` = 1.0.
- Inferred requirements (Pass 2, quote-pinned): 38. `coverage_pct_union` = 0.9535, `S_dev_density` (union) = 0.0465.
- Unmapped inferred rows: INF-004 (the plan must not contain a task that edits the Coder repository, source.md:3) is a prohibition carried by the plan Constraints (tasklist:19) and no task edits that repository, which is intended; INF-031 (the IronClaude repo ships the table as a contract test, source.md:177) is covered in substance by Task 7 acceptance (tasklist:128-131) but the wording differs.
- Weak containment matches worth a human look: INF-009 (the verb never resumes anything, source.md:49) matched Task 5 at ratio 0.6 but is really carried by Task 16 prose (tasklist:248-ff); INF-025 (the migration never switches a job on) matched Task 12 at ratio 0.6 and is pinned in Task 12 acceptance.
- `S_scope` = 16 tasks, `S_domains` = 3 (code under `src/`, tests under `tests/`, docs under `docs/`).

## Routing

- `coverage_degraded: parsed-sparse` (38 inferred > 5 parsed) is a table-wide pre-filter: no Tier 1 stop may fire. Independently, `S_domains` = 3 triggers section 5.3 rule 4 and `S_scope` 16 exceeds the T1 ceiling. Decision: Tier 2.

## Findings (grounded; each cites a line that was Read)

- F1. Task 11 asks `create_args` to build a disabled job when `enabled` is false and to use "the option that creates a job switched off (read `orca automations create --help` once to find it ...; do not invent one)" (tasklist:180), and Task 12 depends on it to keep a disabled job disabled (tasklist:186-ff). The plan gives no outcome when `orca automations create` has NO such option: Task 11's acceptance still requires `create_args("path:/x", enabled=False)` to carry "the disabled option found in the help" (tasklist:186), which cannot be satisfied then, and Task 12's rule "a disabled job stays disabled" has no fallback (only the removal-verb fallback exists). The implementer would have to guess.
- F2. Task 16's last acceptance bullet requires "no absolute path other than the install path of the verb in the call line" (tasklist:260), while the same task requires quoting the answer-to-action table and where the call goes in the script, and the owner check, whose natural wording names `/usr/local/bin/coordinator-ensure` and the lock file `${HOME}/.aidev/coordinator-ensure.lock`; whether those count as absolute paths is undefined, so the bullet may fail a correct document.
- F3. Task 5 says it "Continue[s] the same answer function" as Task 4 (tasklist:88) and its acceptance says "The function is asserted to perform no file write and no Orca call" (tasklist:100), while Task 4 states the same function writes the first-seen record (tasklist:69-75). The two statements are only consistent if the first-seen branch is a separate callee; the plan does not say the assertion applies to the no-terminal branch only.
- F4. Task 14 acceptance says to compare failures "with a run on the branch point" (tasklist:229) but gives no command or how to get that baseline (no worktree may be created by the plan's own rules).
- F5. Task 15 changes three rules, the ask-net bullets and the test in one task (tasklist:234-ff) with a long body; it stands alone (it names every file) but is the largest single blast radius in the plan.

## Recommendations (each names a target)

- Fix F1 by stating the fallback when no create-disabled option exists: the migration stops with `needs-migration` and says so, and the Task 11 acceptance for `enabled=False` is conditional on that option existing (tasklist:180-186).
- Fix F2 by saying the interface document may name the script and lock paths as quoted install paths and limiting the bullet to personal or workstation paths (tasklist:260).
- Fix F3 by saying the no-write assertion applies to the no-connected-terminal branch (tasklist:100).
- F4: name the baseline method (run the same pytest folders on `git stash`-free checkout is not available; state that the failing test ids are listed in the task note instead).

## Self-assessed confidence (not used; the calibrator re-grades)

- Not stated; the blind calibrator supplies `C`.
