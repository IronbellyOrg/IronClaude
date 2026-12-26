b22eae5ca00b2b411d9e4ed4285672c3ab718bf1
Review one task for spec compliance.

Task brief: 
## Task 4: Describe the report-only mark in the sweep command and the engine guide

Depends on: Task 3

Covers: REQ-1264005

In `src/superclaude/commands/sweep.md` add two sentences: what the value `hung` or `helper_hung` of a row's retry state means (a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log or in a helper's), and that it is a request to look, never proof of a stall and never permission to type, interrupt, restart or settle. Run `make sync-dev`. In `docs/developer-guide/sweep-engine.md` add the retry state to the description of what the sweep job publishes and of what the change watcher compares, with the rule's three numbers (2 records, 900 seconds, 420 seconds) and a note on when the watcher wakes, which says the following (M-02). A change for the mark is produced when it appears on a row the watcher reads in full and already holds unmarked and is still there at a second scan at least 240 seconds later, and again when its clearing is confirmed the same way (M-02) (R3-1). A row with a note the watcher lists as unread, which includes every person-started row, wakes nobody (R3-1). A mark that clears before that second scan produces no change (M-02). A row already marked when it is first recorded (the first scan of a new watcher state, a worker row that joins silently, a held row that is promoted) gets no wake of its own for the mark (M-02). A worker row that is still hung and turns live but silent after 45 minutes without a reply wakes once more (M-02). This task edits no rule file: the worker contract, the coordinator skill and the coordinator command stay byte-identical.

Acceptance criteria:
- `make verify-sync` passes after the `sweep.md` edit, and no file under `.claude/` is staged.
- `git diff --stat` for this task lists none of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md`.
- Every existing test in `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/commands/test_coordinator_command.py` passes without edits.
- Start state: none, reads no runtime id at start: src/superclaude/commands/sweep.md:1
(AC ids: T4.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements: attempts of a never-answered request are 305 to 341 seconds apart; a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: b22eae5ca00b2b411d9e4ed4285672c3ab718bf1
Diff against the start snapshot: 
git diff b22eae5ca00b2b411d9e4ed4285672c3ab718bf1 <snapshot of the working tree, untracked files included> -- <the files this task touched>. Files are under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ ; read the current files at their absolute paths.

diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 3a0346f63..563dcee9f 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -67,6 +67,7 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 - **Transcript limits.** A transcript up to 4 MiB (`TRANSCRIPT_TAIL`) is read whole. A larger one is read backward in 1 MiB chunks (`TRANSCRIPT_CHUNK`) from its end, stopping at the first chunk that holds a person's reply, at byte 0, or after 32 MiB (`TRANSCRIPT_SCAN_CAP`); the last case records the source as unscanned with the reason `scan cap` (`SCAN_CAP_REASON`). All in `sweep/probes.py`. A transcript cut without a person's reply is `Ask coverage unknown`: its row id goes to `ask_coverage.unknown_rows` and `ask_coverage.complete` is false.
 - **`excluded_rows`.** A cut transcript row that is older than the sweep window and that the join rules did not leave unjoined on purpose (`joins.left` in `sweep/classify.py`) is left out of ask coverage: its row id goes to `ask_coverage.excluded_rows`, and neither it nor the scan-cap source of its transcript counts against `complete` (`_ask_coverage` in `sweep/report.py`). It is not an answer and not a clean row: `asks relay` reads `excluded_rows` (`excluded_rows` in `asks/relay.py`) and an open ask of that session gets the resolution `coverage_excluded` and is no longer tracked (`asks/store.py`).
 - **The quiet tick.** On the default report folder (`<root>/.dev/sweeps`) a tick whose scan has the same fingerprint (`sweep/contract.py`, `fingerprint`) as the last published pair, where that pair is less than 1800 s old (`QUIET_MAX_AGE_S`) and its report is still on disk, publishes no new pair: it rewrites `latest.json` to name the old report. The trim of old reports in a tick keeps the newest pair whatever its age (`keep_newest`, `_trim_history` in `sweep/commands.py`). The trim never removes a report that git tracks (it reads `git ls-files -z` in the report folder once, before the first deletion, and if that read fails it removes nothing more and writes one stderr line), with the accepted risk that an inherited `GIT_INDEX_FILE` or an absolute `GIT_DIR` can make that list read as empty and no production code guards against it. The state of this rule is `publish.json` in the module's state folder.
+- **The retry state (issue 1264).** Each row publishes `detail.dimensions.retry`: `none`, `hung` or `helper_hung` (`retry_of` in `sweep/classify.py`). A log is hung when its current run of `api-request` records holds at least 2 records (`REQUEST_RUN_MIN`), the first is 900 seconds old or more (`REQUEST_RUN_AGE_S`) and the newest is at most 420 seconds old (`REQUEST_GAP_MAX_S`, also the longest gap inside one run); the constants are in `sweep/models.py`. A row that waits on a person, has an open ask or is settled is never marked. `hung` is the session's own log, `helper_hung` a helper log whose parent wrote nothing since the helper's newest request. The value is one of the paths the change watcher compares (`WATCH_CONSUMED_FIELDS` in `sweep/contract.py`, `FINGERPRINT_FIELDS` in `coord_watch/observation.py`), so it is part of the quiet-tick fingerprint; the request count, the ages and the helper log names are report text only and are never in the JSON. The row keeps its class and rule, and nothing is sent to the session: the sweep and the watcher only report. When the watcher wakes for it: a change is produced when the mark appears on a row the watcher reads in full and already holds unmarked and is still there at a second scan at least 240 seconds later (`HYSTERESIS_S` in `coord_watch/changes.py`), and again when its clearing is confirmed the same way. A row with a note the watcher lists as unread, which includes every person-started row, wakes nobody; the report section counts those rows. A mark that clears before that second scan produces no change. A row already marked when it is first recorded (the first scan of a new watcher state, a worker row that joins silently, a held row that is promoted) gets no wake of its own for the mark. A worker row that is still hung and turns live but silent after 45 minutes without a reply wakes once more. Rows in all these cases still appear in the report section "Sessions in a request loop".
 
 **Commands.** `superclaude engine tick --root <checkout> [--module NAME]` prints one JSON object with `schema_version`, `status` (`skipped_overlap`, `nothing_due` or `ran`), `root` and per module `name`, `status`, `reason_code`, `duration_s`. It exits 0 for those three outcomes (a module's own `failed` is in its record), 2 for a usage error (a module name that is not a registered `engine-tick` module) and 1 only when the controller itself fails. `--module asks` runs the sweep and then the relay, because `asks` needs the sweep. `superclaude engine status [--root <checkout>] [--json]` writes nothing and takes no lock; it prints per module the trigger, cadence, state record and health. A tick module is unhealthy when its state is absent or unusable, or its `last_complete_scan_at` is absent or older than 600 s; that holds for `sweep`, `asks` and `coord_watch` (`cli/engine/cli.py`, `_health`). It also prints one line starting `WARNING:` for a tick module whose `degraded_since` is 3600 s old or more (`WARN_DEGRADED_S`; the row's `warning` key with `--json`): the module, the time since which no run has succeeded, the whole minutes and the last `reason_code` (`none recorded` when there is none). The Run-ledger `last_scan_at` that `asks net-status` reads is a second view of the relay's last complete scan. The exit codes and the JSON shape are design proposals the owner confirms.
 
diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index 047a13c63..2339c8261 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -15,6 +15,8 @@ Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees
 
 `working` rests first on the session's own log: a reply, its own or a helper's, in the last 45 minutes can make a session `working`, even when Orca reports its job as succeeded, partial, failed or stopped (a closed job). The rules for `waiting on a person` are tried before it and can take the row. `live but silent` is a request to look at a worker, never a stall verdict. Only a worker with an Orca row and a readable log joined to it can get it, when the sweep read no reply from the session in the last 45 minutes and either Orca still calls the worker live, or a reply, its own or a helper's, came after Orca closed the job. One exception to the 45 minutes: when the session's log shows that its turn ended with nothing left to wait for (no unfinished background job or helper, no wakeup, cron, scheduled task or `worker-start`) and no helper log is newer, a live worker whose job is not closed, or one that replied after the close as above, is reported `live but silent` at once. When the log cannot show that, the 45 minutes apply. One command that runs longer than 45 minutes can look the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
 
+A row's retry state is `hung` or `helper_hung` when the sweep read a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log (`hung`) or in the log of one of its helpers (`helper_hung`); every other row has `none`, and the report lists the marked rows under "Sessions in a request loop". The mark is a request to look, never proof of a stall and never permission to type into the session, interrupt it, restart it or settle it.
+
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 
 `/sc:sweep` is coordinator or person only. It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:40:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: No symbol changed: two documentation files only. Dependents found by Grep: tests/engine/test_runbook.py reads docs/developer-guide/sweep-engine.md (passes, not edited); make verify-sync compares src/superclaude/commands/sweep.md with its dev copy (passes after make sync-dev). Checks the implementer ran, for the reviewer to re-run and not to trust: make verify-sync printed All components in sync; the staged file list holds only paths under .dev; tests/skills/test_worker_contract.py, tests/skills/test_coordinator_protocol.py and tests/commands/test_coordinator_command.py pass and are not edited; the three rule files are not in the diff.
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
