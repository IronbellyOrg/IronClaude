ae2b3fa7aa6fcb161f2c5d522a0f96af4e4a8c23
Review one task for spec compliance.

Task brief: ## Task 17: Update the developer guide

Depends on: Task 4, Task 8, Task 10

Covers: REQ-1330001, REQ-1330002

Edit `docs/developer-guide/sweep-engine.md` in three places (design spec section 9 and DR-9):
- The `ModuleContext` row of the module-contract table (line 37): the cell already ends with "A module never reads the working folder."; replace that last sentence by "A module never reads the working folder; the checkout is `root`, an absolute path from `--root`."
- A new paragraph "The worker's working folder (issue 1330)" directly after the "Process model" paragraph (line 23). It states: the worker starts in `/` and why; `worker_cwd` refuses a root of `/` and a `/` that is not owned by root or the engine user or that others can write, with the reason on stderr; the `_worker_env` cleaning stays because a working folder does not stop an absolute path into the checkout, and an absolute startup option into the checkout (`BASH_ENV=/<checkout>/x.sh`, an absolute `--require`) is that separate concern; a module never passes `cwd=root`, and a test in `tests/engine/test_callsite_inventory.py` fails on any new `cwd=` or `os.chdir` site; the state home is resolved once to an absolute path, and `XDG_STATE_HOME`, `SUPERCLAUDE_RUN_LEDGER` and `SUPERCLAUDE_ASK_LEDGER` are made absolute (ledger values that start with `~` are left to the worker); `/` is an ancestor of every checkout and holds writable folders (`/tmp`, `/var/tmp`, `/dev/shm`), so no module may build a relative name that starts there or spells the checkout's own path; unsupported on the tick path: a state home inside the checkout, a relative `HOME` for anything but engine state, `TMPDIR`, `SSH_*`, `GIT_*`, a relative `XDG_STATE_HOME` for `engine status` run from another folder, and `ORCA_CLI_CWD`; a tick with no Orca identity takes the Run ledger, so it needs a present, fresh one (`superclaude sweep ledger` first). It says nothing that implies a schedule is installed.
- The "Cutover step 1 (FU-4)" paragraph (line 115): add the precondition "An identity-less tick uses the Run ledger; run `superclaude sweep ledger` first."

The proof that the issue's first acceptance criterion names is run here, after the last edit of the plan: `uv run pytest tests/engine tests/sweep tests/asks -q` and `make lint`, with their output saved to `./artifacts/acceptance-run.log`.

Acceptance criteria:
- `uv run pytest tests/engine tests/sweep tests/asks -q` passes as one command, and `make lint` passes; the combined output is in `./artifacts/acceptance-run.log`, which also notes whether the `bash_env` and `node_options` cases executed.
- The guide describes the new rule: the row, the new paragraph and the precondition are present, and the paragraph sits after the "Process model" paragraph and before "Configuration, registration and state location".
- No sentence in the guide says the worker runs in the checkout or that a schedule is installed; the cron example (lines 105-111) is unchanged and still marked "Documented, not installed".
- The paragraph names each unsupported value listed above, and `git diff` of the guide shows only these three edits.

AC ids (Ti.ACk):
T17.AC1: `uv run pytest tests/engine tests/sweep tests/asks -q` passes as one command, and `make lint` passes; the combined output is in `./artifacts/acceptance-run.log`, which also notes whether the `bash_env` and `node_options` cases executed.
T17.AC2: The guide describes the new rule: the row, the new paragraph and the precondition are present, and the paragraph sits after the "Process model" paragraph and before "Configuration, registration and state location".
T17.AC3: No sentence in the guide says the worker runs in the checkout or that a schedule is installed; the cron example (lines 105-111) is unchanged and still marked "Documented, not installed".
T17.AC4: The paragraph names each unsupported value listed above, and `git diff` of the guide shows only these three edits.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: ae2b3fa7aa6fcb161f2c5d522a0f96af4e4a8c23
Diff against the start snapshot: 
--- file docs/developer-guide/sweep-engine.md ---
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -22,6 +22,8 @@
 
 **Process model.** One command, `superclaude engine tick --root <checkout>`, meant to run once a minute from cron; no resident process. `engine/schedule.py` holds the non-waiting tick lock and the due rule, and `engine/worker.py` runs the due modules in a child process group with its own deadline. The Orca automation and its precheck (`asks relay --check`) stay as they are in Stage 1.
 
+**The worker's working folder (issue 1330).** The worker starts in `/`, never in the scanned checkout, so a relative program name, a relative `PATH` entry or an empty `PATH` element cannot resolve to a file the checkout planted. The checkout reaches a module only as the absolute `ctx.root`, taken from `--root`. `worker_cwd` in `engine/worker.py` refuses to start when the root is `/` itself, when `/` is not owned by root or the engine user, or when group or others can write it; `engine tick` then exits 1 with one fixed reason on stderr (`root_holds_cwd`, `cwd_not_owned` or `cwd_group_or_other_writable`) and writes nothing. The cleaning of the worker's environment in `_worker_env` stays, because a working folder does not stop an absolute path into the checkout; an absolute startup option into the checkout (`BASH_ENV=/<checkout>/x.sh`, an absolute `--require` in `NODE_OPTIONS`) is that separate concern. A module never passes `cwd=root` to a child, and a test in `tests/engine/test_callsite_inventory.py` fails on any new `cwd=` or `os.chdir` site. The state home is resolved once to an absolute path, and `XDG_STATE_HOME`, `SUPERCLAUDE_RUN_LEDGER` and `SUPERCLAUDE_ASK_LEDGER` are made absolute for the worker (a ledger value that starts with `~` is left for the worker to expand). `/` is an ancestor of every checkout and holds writable folders (`/tmp`, `/var/tmp`, `/dev/shm`), so no module may build a relative name that starts there or spells the checkout's own path. Not supported on the tick path: a state home inside the checkout, a relative `HOME` for anything but engine state, `TMPDIR`, `SSH_*`, `GIT_*`, a relative `XDG_STATE_HOME` for `engine status` run from another folder, and `ORCA_CLI_CWD`. A tick with no Orca identity takes the Run ledger instead of asking Orca which Run it belongs to, so it needs a present, fresh one (run `superclaude sweep ledger` first).
+
 **Configuration, registration and state location.** Frequency is `ModuleSpec.cadence_s`. Each module declares one frozen `SPEC` in its own package (`sweep/module.py`, `asks/module.py`). `engine/registry.py` holds the tuple `MODULES` of `"module:attr"` strings and imports them inside `modules()` only. There is no config file. Engine state lives under `$XDG_STATE_HOME/superclaude/engine/<root-key>/`; the files the modules already own (`asks.json`, `run-ledger.json`) stay where they are.
 
 **Why `issue_watch` does not become a module.** It launches paid agents, which is a write path, while both Stage 1 modules are read-only, and folding it in removes no defect. The engine copies its lock pattern (a non-waiting `flock`) and does not import it.
@@ -34,7 +36,7 @@
 |---|---|
 | `ModuleSpec` | `name`, `module` (a `"package.module:attr"` string), `trigger` (`engine-tick` or `orca-automation`), `cadence_s`, `timeout_s`, `allowlist` |
 | `Allowlist` | `orca` and `git` templates, with an optional checker for each |
-| `ModuleContext` | `now`, `deadline` (a `time.monotonic()` value), `root` (the resolved checkout), `state_dir`, `params`. A module never reads the working folder. |
+| `ModuleContext` | `now`, `deadline` (a `time.monotonic()` value), `root` (the resolved checkout), `state_dir`, `params`. A module never reads the working folder; the checkout is `root`, an absolute path from `--root`. |
 | `ModuleOutput` | `ok`, `payload`, `reason`, `exit_code` |
 | `Module` (Protocol) | `gather`, `ingest`, `process`, `output`. In Stage 1 `ingest` is the identity for both modules. |
 
@@ -112,7 +114,7 @@
 
 The tick is safe to start every minute: a second tick that finds the lock held prints `skipped_overlap` and exits 0, and a tick with nothing due starts no worker and ends in under a second. `tick` exits 0 for a module that failed, so cron does not mail on every failed attempt.
 
-**Cutover step 1 (FU-4).** Install the line above, so the tick runs the sweep module only. It starts when Stage 1 is merged and the owner says go. It is not installed.
+**Cutover step 1 (FU-4).** Install the line above, so the tick runs the sweep module only. It starts when Stage 1 is merged and the owner says go. It is not installed. An identity-less tick uses the Run ledger; run `superclaude sweep ledger` first.
 
 **Cutover step 2 (FU-7).** The engine's wake send, the ask net joining the tick, `net.TRIGGER` derived from the asks module, and the Orca automation switched off in the same owner step with its rollback written out. It starts when every step-2 precondition is met, including the live send check (X-006), and the owner says go. It is not installed. The kill-point tests for the ask send are a precondition of this step, not of Stage 1.
 

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: documentation only; no code symbol changed. The combined acceptance run of the task (pytest over tests/engine, tests/sweep and tests/asks, make lint, and the executed bash_env and node_options cases) is ./artifacts/acceptance-run.log in the package artifacts folder /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/acceptance-run.log:<line>). `git diff --stat -- docs` of the whole working tree shows only this guide: 4 insertions, 2 deletions (three edits). Names the paragraph states may be checked against the code: worker_cwd and _worker_env in src/superclaude/cli/engine/worker.py, the three fixed tokens, the test in tests/engine/test_callsite_inventory.py.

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
