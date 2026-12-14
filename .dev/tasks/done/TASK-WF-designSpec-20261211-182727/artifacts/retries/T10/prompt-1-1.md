6069afdf925491da2c5f8214be0a1ce140f681f0
Review one task for spec compliance.

Task brief: ## Task 10: Document the build, record the upgrade rule and write the post-build smoke procedure

Depends on: Task 9

Covers: REQ-1062001

In `docs/designs/issue-watcher.md` update the passages that state a 12-element launch argv: the sentence at line 636 ("Launch argv (FR-013), exactly 12 elements"), the T10 row at line 684 and the AC-8 row at line 920. They now say: 12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id; the id is watcher-made (13 digits of UTC milliseconds, a dash, 32 hex digits), saved with the `pending` entry before the call and kept when the launch ends `unknown`; cite the Orca source for the client-side id (`cli/agent-launch-request.js` lines 52-62 and 79-103) and state the caller-identity limit (a replay from another caller identity may be admitted as a new session: UNVERIFIED). In `docs/designs/issue-watcher-live-test.md`, in the section "Watcher-made id live test (issue 1062)", append a "Built" line, the rule that row `L1062-P1` is repeated after each Orca upgrade, the rule that evidence for a different Orca version is version-bound, and a subsection "Post-build smoke (not yet run)" with the procedure: a PATH-first wrapper that passes the `skills list --json` probe through to the real Orca, an isolated `state_dir` (a config key), the production cron paused, one cycle on a disposable issue approved in chat, and the record showing the `pending` entry holding the id at call time, captured by the PATH-first wrapper, which copies the isolated `state_dir`'s dispatch file at the moment Orca is called (the copy is the evidence). Do not edit any existing U row, the three `L1062` rows or the `Ruling:` line. Do not stash, check out or revert either docs file, because the working tree holds the only copy of the Stage 1 and Stage 2 rows.

Acceptance criteria:
T10.AC1: The recorded live test of the watcher-made id stays in `docs/designs/issue-watcher-live-test.md` with its three PASS rows, its observed counts of sessions and submitted prompts and the single `Ruling:` line of the owner's decision in chat to build, and a search of the file for the decision line finds exactly one.
T10.AC2: `docs/designs/issue-watcher.md` no longer says the launch argv is exactly 12 elements without the 14-element case, and a search of both files finds the words "Built" and "repeat" with the Orca upgrade rule, and finds the heading "Post-build smoke (not yet run)" until Task 11 records the run and "Post-build smoke (run <date>)" after it.
T10.AC3: `uv run pytest tests/issue_watch/test_auto_retry_gate.py -q` passes with no edit to that test, no line starting with `U1`, `U2` or `U9` was added, `make verify-sync` still passes, and at the start of Task 10 the two docs files were copied into ./artifacts/task10-before/ (the live-test record already holds about 61 uncommitted lines that this task did not write, so a path-limited diff would still show them), and when Task 10 ends, comparing `docs/designs/issue-watcher-live-test.md` with its baseline copy shows only added lines and no removed or changed line, and comparing `docs/designs/issue-watcher.md` with its baseline copy shows changes only in the three passages named in Task 10's body (the sentence at line 636, the T10 row at line 684, the AC-8 row at line 920) and no other changed line (F1).
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 6069afdf925491da2c5f8214be0a1ce140f681f0
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-live-test.md b/docs/designs/issue-watcher-live-test.md
index 4b6b063e3..baa97352d 100644
--- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -238,3 +238,22 @@ What the owner should weigh, from the limits above and from the requirements:
 - The build is about 100 non-test lines in `launch.py`, `record.py`, `cycle.py` and `cli.py`, plus test updates (design section 7).
 
 Ruling: build. 2026-12-11T17:36Z, the owner in the coordinator chat: "1062 - build", after reading the Stage 1 results above. Relayed to the session agent by the coordinator's message of 2026-12-11 about 17:37Z; the session agent did not see the owner's original words. The ruling accepts the version-bound contract risk stated above (requirements Q1).
+
+Built (2026-12-11): after the ruling `build`, the watcher makes its own operation id for the first launch of a cycle. The id is 13 digits of UTC milliseconds, a dash and 32 lowercase hex digits (`launch.new_operation_id`). The cycle saves it with the `pending` entry before it calls Orca, sends it as `--retry-launch <id>` before `--json` (a 14-element argv, where the 12-element argv had none), and keeps it when the launch ends `unknown`. `AUTO_RETRY_ALLOWED` stays False. The design text is in `docs/designs/issue-watcher.md` (launch argv, rows T10 and AC-8).
+
+Upgrade rule: row `L1062-P1` is repeated after each Orca upgrade. The repeat is the same test with a new attempt marker, and its result is added here as a new line.
+
+Version rule: evidence for a different Orca version is version-bound. The three rows above passed on Orca `1.4.245-aidev02.5fa1a6608658` only, and they say nothing about any other version.
+
+### Post-build smoke (not yet run)
+
+This is the written procedure only. It starts no Orca session and has not been run. It needs a run approval given in chat, as the Stage 1 test did.
+
+1. Approvals: the owner approves in chat one disposable issue (outside the approved set, with a title that says it is a test) and, as a separate message, the run of one cycle. Nothing starts before both are in chat.
+2. Pause the production cron, and check that it is paused before the run. Do not touch any other repository's watcher.
+3. Isolated state: use a copy of the watcher config whose `state_dir` (a config key) points to a new empty directory, so the production store is never read or written. Create the state with `superclaude issue-watch init-state --config <that copy>`.
+4. PATH-first wrapper: put a small executable named `orca` first on `PATH`. It passes the `skills list --json` probe through to the real Orca and prints its reply unchanged. For `agent launch` it first copies the isolated `state_dir`'s `dispatch.json` to an evidence file, at the moment Orca is called, and then runs the real Orca with the same arguments and returns its exit code and output. The copy is the evidence.
+5. Run one cycle against the disposable issue with the isolated config. Stop at the first failure or any second session.
+6. Read the evidence file: the `pending` entry in the copy holds the id, the prompt and the approval at call time, and the id matches `^\d{13}-[0-9a-f]{32}$`. Then read the final record: the entry shows the same id after the launch (`launched`, or `unknown` with the id kept). Check that the worktree has exactly one session (the counting method of `.dev/issues/1062/live-test/counting-method.md`).
+7. Restore: remove the wrapper from `PATH`, resume the production cron, and close the disposable issue and its worktree through the coordinator.
+8. Record the run here: change this heading to `Post-build smoke (run <date>)`, add the evidence file path, the id, the session count and the Orca version.
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 4d29e0608..0a69ede96 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -633,7 +633,7 @@ Probe (`launch.find_orca(runner, which) -> str | None`):
 
 `orca skills list --help` (Orca 1.4.245) confirms the probe "reads bundled guide metadata locally without contacting the Orca runtime" and prints "a topics array", so the probe is safe before any GitHub call.
 
-Launch argv (FR-013), exactly 12 elements, built by `launch.launch_argv(orca, worktree, prompt) -> list[str]`:
+Launch argv (FR-013), 12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id; the 12-element list is built by `launch.launch_argv(orca, worktree, prompt) -> list[str]` and the 14-element form is `launch.retry_argv`, the same list with `"--retry-launch", <id>` before `"--json"`. The id is watcher-made (`launch.new_operation_id`: 13 digits of UTC milliseconds, a dash, 32 lowercase hex digits), saved with the `pending` entry before the call and kept when the launch ends `unknown`. A client-made id rests on the Orca source (`cli/agent-launch-request.js` lines 52-62 and 79-103) and on the live rows of the live-test record, so it is observed behaviour and not a promised contract. Caller-identity limit: a replay from another caller identity may be admitted as a new session (UNVERIFIED). The 12-element list:
 
 ```text
 [orca, "agent", "launch", "--agent", ORCA_AGENT, "--worktree", "path:" + worktree,
@@ -681,7 +681,7 @@ The worst case is therefore 120 s of reads, then a 120 s launch, ending at 240 s
 | T7 | `host` (`socket.gethostname()`) and `login` on every line | `audit.py` | audit schema test |
 | T8 | 0600/0700; `created_at` floor; exit 6 on damage | `record.py` | `test_record.py`, truncated and missing fixtures |
 | T9 | Only G1 to G7 forms | `github.py` | `FakeRunner` exits 99 on any other argv; NFR-002 prefix test |
-| T10 | Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2) | runbook | launch argv equality test (12 elements, no extra flag) |
+| T10 | Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2) | runbook | launch argv equality test (12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own watcher-made id, no extra flag; the id is saved with the `pending` entry before the call and kept when the launch ends `unknown`; client-side id source `cli/agent-launch-request.js` lines 52-62 and 79-103; a replay from another caller identity may be admitted as a new session: UNVERIFIED) |
 | T11 | Closed audit schema; stderr capped at 500 bytes and kept out of audit lines | `runner.py`, `audit.py` | `test_no_text.py` with a `PWNED-TITLE` stderr |
 | T12 | `max_candidates`, call cap, day cap, exit 4 at 100 | `cycle.py`, `record.py` | `test_cycle.py` budget and acceptance tests |
 | T13 | `lstat`, `S_ISREG`, `st_uid`, mode `& 0o022 == 0`, line regex, at least one ID (none is allowed when `approver_roles` is `"on"`) | `cycle.validate_approvers` | `test_cycle.py` (0664, empty, foreign owner, login line, symlink) |
@@ -917,7 +917,7 @@ All criteria run under `uv run pytest tests/issue_watch/` with fakes or PATH stu
 | AC-5 | An own-login marker comment yields `claimed` and no launch | FR-009 |
 | AC-6 | `pending` with `launches` 1 is saved before the launcher is called; the re-read failure skips | FR-010, FR-011 |
 | AC-7 | Every recorded prompt matches the D3 regex over the hostile corpus; non-int input raises | FR-012, NFR-001 |
-| AC-8 | Launch argv equals the 12-element list; outcome table maps to `launched`, `failed`, `unknown`, `abandoned` | FR-013, FR-014 |
+| AC-8 | Launch argv equals the 12-element list, or the 14-element list with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id (the id is watcher-made, 13 digits of UTC milliseconds, a dash, 32 hex digits, saved with the `pending` entry before the call and kept when the launch ends `unknown`; source `cli/agent-launch-request.js` lines 52-62 and 79-103; a replay from another caller identity may be admitted as a new session: UNVERIFIED); outcome table maps to `launched`, `failed`, `unknown`, `abandoned` | FR-013, FR-014 |
 | AC-9 | While `launch.AUTO_RETRY_ALLOWED` is False the cycle never replays; with it True, an `unknown` entry is replayed at most once (T-14 is saved before the call, T-15 records the result), in the next cycle, never as a fresh launch, and a replay re-reads the issue's edits and comments against the approval before it calls Orca (an edit after the approval closes the allowance unspent, `edited_after_approval` then `retry_not_attempted`; the check runs twice, once at step 4 and again right before the durable save, and a change made after the second read, while the claim runs, is a known limit until a snapshot hand-off exists); `status` lists `retry_state`, `retry_at` and `retry_reason`, and the full retry argv only while the gate is closed and the retry is not closed | FR-015, FR-021 |
 | AC-10 | Budget, day cap and `consumed_log` hold through `reset`; acceptance property passes | FR-016, FR-023, FR-024, NFR-009 |
 | AC-11 | Second process exits 75; symlinked or foreign lock exits 6 | FR-017 |

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
Orchestrator note (extras, not part of the diff): the implementer ran the repository's verify-sync make target. It exits non-zero with "Drift detected" and lists about 20 skills as MISSING in the project skills mirror folder (for example ccsession-tag, sc-adversarial-protocol, sc-coordinator-protocol). It reports nothing about the two docs files. This worktree's mirror folder was never filled by the sync-dev make target, so the failure looks like a property of the worktree and not of the delivered text. It was not run against a clean baseline. Judge for yourself whether Task 10's third acceptance bullet ("make verify-sync still passes") is unmet by the delivered text, and answer ac-outcome-missing honestly. The baseline copies of the two docs files are in ./artifacts/task10-before/ (package-relative).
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
