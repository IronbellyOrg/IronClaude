67e9ffd3678edcc8eef04194cd655c44296e3c2a
Review one task for spec compliance.

Task brief: ## Task 12: Record the Orca identity comparison

Depends on: Task 11

Create `./artifacts/orca-identity-check.md` in this package (design spec section 8.1, tier 4, and section 12, limit 4). It records, with the date, the host and the Orca version (`orca-ide --version` if the CLI answers): the output of `orca-ide orchestration run-current` run from `/` and from the checkout, once with the identity variables set as they are in this session and once under `env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD`; and one `engine tick` run without identity (`uv run superclaude engine tick --root <checkout>` under that environment) showing that the sweep took the ledger fallback. `ORCA_CLI_CWD` is unset because the installed Orca CLI reads it before its own working folder. The four `run-current` calls are read-only. The `engine tick` is not: it takes the tick lock, writes engine state under the state folder, publishes a report and `latest.json` and trims history under the checkout's gitignored `.dev/sweeps/` (`src/superclaude/cli/sweep/module.py:107-128`). Run it with `XDG_STATE_HOME` set to a temporary folder so no engine state lands in the real state folder, and with `SUPERCLAUDE_RUN_LEDGER` set to a Run ledger file written for the check (F1: `ledger_path` reads that variable before `XDG_STATE_HOME`, `src/superclaude/cli/sweep/ledger.py:366-372`, so a temporary `XDG_STATE_HOME` alone leaves the tick with no ledger and ends in the "no ledger" error); say in the file which folders it wrote to and which ledger file it used. If the environment refuses to run the Orca CLI, the file says so, with the refusal text, and marks the comparison as not run.

Acceptance criteria:
- The file exists and holds, for each of the four `run-current` runs, either the command output (with Run ids shortened to their first 8 characters) or the exact reason it could not be run.
- The file states in one line whether the two runs with identity matched from `/` and from the checkout, or that this was not established.
- The file records the identity-free tick result, or why it could not be run, names the folders that tick wrote to and the ledger file it used (F1), and contains no secret or token.

AC ids (Ti.ACk):
T12.AC1: The file exists and holds, for each of the four `run-current` runs, either the command output (with Run ids shortened to their first 8 characters) or the exact reason it could not be run.
T12.AC2: The file states in one line whether the two runs with identity matched from `/` and from the checkout, or that this was not established.
T12.AC3: The file records the identity-free tick result, or why it could not be run, names the folders that tick wrote to and the ledger file it used (F1), and contains no secret or token.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 67e9ffd3678edcc8eef04194cd655c44296e3c2a
Diff against the start snapshot: 
--- file .dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/orca-identity-check.md ---
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/orca-identity-check.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/orca-identity-check.md
@@ -0,0 +1,56 @@
+# Orca identity comparison (issue 1330, task 12)
+
+- Date (UTC): 2026-12-13T00:40:21Z
+- Host: Linux 6.8.0-155-generic (a Coder workspace)
+- Orca version: 1.4.245-aidev02.5fa1a6608658
+- Identity variables set in this session (names only, values never recorded): ORCA_TERMINAL_HANDLE 
+- Run ids are shortened to their first 8 characters.
+
+## The four read-only run-current calls
+
+### 1. from / with the identity of this session
+
+```
+No Run is bound to this terminal.
+exit=0
+```
+
+### 2. from the checkout with the identity of this session
+
+```
+No Run is bound to this terminal.
+exit=0
+```
+
+### 3. from / without identity (env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD)
+
+```
+Could not determine the sender terminal for this orchestration command. Pass --from with your own terminal's handle — another pane's handle would act on its mailbox — or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set.
+exit=1
+```
+
+### 4. from the checkout without identity (same env -u)
+
+```
+Could not determine the sender terminal for this orchestration command. Pass --from with your own terminal's handle — another pane's handle would act on its mailbox — or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set.
+exit=1
+```
+
+## The identity-free engine tick
+
+Command: `env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD XDG_STATE_HOME=/tmp/sc1330-t12/state SUPERCLAUDE_RUN_LEDGER=/tmp/sc1330-t12/run-ledger.json uv run superclaude engine tick --root <checkout>`
+
+```
+{"modules": [{"duration_s": 41.0, "name": "sweep", "reason_code": null, "status": "success"}], "root": "/home/coder/workspaces/worktrees/IronClaude/issue-1330", "schema_version": 1, "status": "ran"}
+exit=0
+```
+
+Folders written by that tick: engine state under `/tmp/sc1330-t12/state` (temporary); the report and `latest.json` under the checkout's gitignored `.dev/sweeps/`. Ledger file used: `/tmp/sc1330-t12/run-ledger.json` (written for this check, no Runs). The real state folder and the real Run ledger were not touched.
+
+## Result
+
+- Match with identity: calls 1 and 2 gave the same answer from `/` and from the checkout ("No Run is bound to this terminal."), but no Run was bound to this terminal, so a match of Run ids was not established.
+- Without identity: calls 3 and 4 both failed with exit 1 ("Could not determine the sender terminal ..."). On this Orca version the CLI does not guess a terminal from the folder once `ORCA_TERMINAL_HANDLE` is gone (this session sets no `ORCA_AGENT_SESSION_ID`), so the folder guess the design feared was not reproduced here. The guard of Task 10 stays as a safeguard for a terminal or version where the guess applies; a failed `run-current` also ends in the same Run-ledger branch.
+- The identity-free tick ran: status `ran`, the sweep module `success` in 41 s. Line 3 of its report (`.dev/sweeps/20261213-004022-sweep.md`, gitignored) reads "Run ids from the Run ledger built 2026-12-13T00:00:00Z", so the sweep took the ledger fallback.
+- Side effect found: the tick's history trim removed four old reports under `.dev/sweeps/` that are tracked in git (names starting `20261117-` and `20261121-`). They were restored with `git restore -- .dev/sweeps`, so the working tree and this change do not delete them. A later tick on a checkout with tracked reports will do the same, which is outside the scope of issue 1330.
+- No secret, token or identity value is recorded in this file (variable names only).

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: no production symbol changed; this task writes one evidence file. The orchestrator ran the five commands for real on this host and the file holds their output with Run ids shortened. The tick also trimmed four tracked old reports under .dev/sweeps/; the orchestrator restored them with `git restore -- .dev/sweeps` (the working tree shows no deletion there). A tick-written report at .dev/sweeps/20261213-004022-sweep.md (gitignored) exists in the checkout and its third line reads "Run ids from the Run ledger built 2026-12-13T00:00:00Z"; you may read it. The run ledger used was /tmp/sc1330-t12/run-ledger.json and the temporary state folder /tmp/sc1330-t12/state; you may read those too.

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
