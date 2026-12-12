633e69f91722c9bb590dae0b72575fba91d95abb
Review one task for spec compliance.

Task brief: ## Task 7: Update the documentation and run the free gates

Depends on: Task 6

Change `docs/user-guide/commands.md` (the size-limits line that says "4 MiB of a transcript tail") to describe the read rule: a transcript up to 4 MiB is read whole; a larger one is read back from the end in 1 MiB chunks to the last person's reply, at most 32 MiB per file (use the values the code holds); a file that hits the cap is listed in `unknown_rows` and as an unscanned ask source. Search `src/superclaude/core/WORKER-CONTRACT.md` for any statement of a window size or of the cut-tail rule and record the command and result in `./artifacts/t7-docs-check.md` (the expected result is that S14 names no size and stays unchanged). Record in the same file that `docs/designs/orchestrator-mode.md` and `docs/designs/orchestrator-mode-review-3.md` stay unchanged as dated design records that already say 256 KiB. Run the gates last: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/` and `make test`.

Acceptance criteria:
- `docs/user-guide/commands.md` states the whole-read limit, the chunk size, the byte cap and the two named outcomes with the values the code holds; `grep -n "4 MiB of a transcript tail" docs/user-guide/commands.md` finds nothing.
- `./artifacts/t7-docs-check.md` records the WORKER-CONTRACT.md search (command and result) and the decision on the two design documents.
- The three pytest and lint gates pass; `make test` passes, or its only failure is `tests/cli/test_verify_sync_hooks.py` on a stale gitignored `.claude/` copy (repaired by `make sync-dev`, which stages nothing), named with that cause in the file; any other failure is a failure of this task.
- `git status` shows nothing staged or changed under `.claude/`.

AC ids (in source order):
T7.AC1: `docs/user-guide/commands.md` states the whole-read limit, the chunk size, the byte cap and the two named outcomes with the values the code holds; `grep -n "4 MiB of a transcript tail" docs/user-guide/commands.md` finds nothing.
T7.AC2: `./artifacts/t7-docs-check.md` records the WORKER-CONTRACT.md search (command and result) and the decision on the two design documents.
T7.AC3: The three pytest and lint gates pass; `make test` passes, or its only failure is `tests/cli/test_verify_sync_hooks.py` on a stale gitignored `.claude/` copy (repaired by `make sync-dev`, which stages nothing), named with that cause in the file; any other failure is a failure of this task.
T7.AC4: `git status` shows nothing staged or changed under `.claude/`.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/`.
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read above 4 MiB, and what is said when a bound stops the read, changes.
- A file up to `TRANSCRIPT_TAIL` (4 MiB, value unchanged) is read whole as PR 1259 does (decision D1 of the source): its `tail_complete` and `first_record_ts` do not change.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The 90 s sweep time budget (`Budget`) does not change.
- Tasks 2 to 7 edit files under `src/`, `tests/` or `docs/` and wait for the owner's go through COORD-IronClaude; Task 1 is read-only.
- Large-file tests patch the limits small with `monkeypatch.setattr(probes, ..., raising=False)` (for example `TRANSCRIPT_TAIL` 64 KiB, `TRANSCRIPT_CHUNK` 16 KiB, `TRANSCRIPT_SCAN_CAP` 256 KiB) so no test writes a file over a few hundred KiB; the real limits are pinned by `test_byte_limits_are_pinned`.
- Optional per-file cache keyed by path, size and mtime: not built here; the owner decides after Task 6 (recommended only if the 90 s budget is missed).
- No paid run. Gates: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside the tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`.
- The goal is per file: the scan-wide `ask_coverage.complete` stays False while any file is unknown or unscanned, whatever the cause, and this plan does not promise it becomes True. Found, not changed: coverage also counts other projects' transcripts (a separate decision for the owner).
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.
Start sha: 633e69f91722c9bb590dae0b72575fba91d95abb
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-docs-check.md b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-docs-check.md
new file mode 100644
index 000000000..6400b228d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-docs-check.md
@@ -0,0 +1,32 @@
+# Task 7: documentation change and the WORKER-CONTRACT.md search
+
+## Change made
+
+`docs/user-guide/commands.md`, the size-limits line of the `/sc:sweep` section (line 667): the words "4 MiB of a transcript tail" are gone. The line now says: a transcript up to 4 MiB is read whole; a larger one is read back from its end in 1 MiB chunks to the last person's reply, at most 32 MiB per file; a file that reaches that cap without a person's reply is listed in `unknown_rows` and as an unscanned ask source (a `claude project ... scan cap` row), so the scan is not reported as complete. The values are the ones the code holds (`TRANSCRIPT_TAIL`, `TRANSCRIPT_CHUNK`, `TRANSCRIPT_SCAN_CAP` in `src/superclaude/cli/sweep/probes.py`).
+
+Check: `grep -c "4 MiB of a transcript tail" docs/user-guide/commands.md` prints `0`.
+
+## WORKER-CONTRACT.md search
+
+Commands and results (`src/superclaude/core/WORKER-CONTRACT.md`):
+
+1. `grep -n -i -E "256 KiB|4 MiB|MiB of a transcript|transcript tail" src/superclaude/core/WORKER-CONTRACT.md`: matches only the phrase "transcript tail" (lines 139, 174, 181 and 182: the sweep's probe list, S14 and the A1b/A2 steps). No line names a size.
+2. `grep -n -i -E "[0-9]+ ?(KiB|MiB|KB|MB)|window" src/superclaude/core/WORKER-CONTRACT.md`: the matches (lines 48, 139, 157, 164, 219, 301) are about a worker's declared heartbeat window or an unrelated word; none states a transcript window size or a cut-tail size.
+
+Result: S14 names no size and says nothing that the backward read makes untrue, so `WORKER-CONTRACT.md` stays unchanged.
+
+## Design documents
+
+`docs/designs/orchestrator-mode.md` and `docs/designs/orchestrator-mode-review-3.md` stay unchanged: they are dated design records that already say 256 KiB (the window before issue 1142), not user documentation of the current limits. The other `docs/designs/` files that contain "256 KiB" (`issue-watcher.md`, `issue-watcher-setup.md`, `orchestrator-mode-review-2.md`) are not about the transcript read (the watcher ones are about the audit log) and are not touched.
+
+## Gates
+
+Output in `./t7-gates.log` (pytest of `tests/sweep tests/asks tests/paid`, `make lint`, `uv run ruff format --check src/ tests/`) and in the `make test` entry below.
+
+`.claude/`: `git status --short .claude` prints nothing (checked after `make test`).
+
+## `make test`
+
+Command: `make test` (started 2026-12-11T17:36Z, took 35 min 18 s; full output in `/tmp/ic-maketest.log`, not kept in the package because it is about 35,700 lines).
+
+Result: `1 failed, 35305 passed, 71 skipped, 2 xfailed`. The one failure is `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`, the failure the plan allows when the cause is a stale gitignored `.claude/` copy. Cause, from the failing assertion text: `make verify-sync` reports `DIFFERS` for many skills that this task did not touch (for example `ccsession-tag`, `sc-adversarial-protocol`, `sc-closeout-protocol`: files under `src/superclaude/skills/...` and `.claude/skills/...` differ, and `src/superclaude/skills/sc-adversarial-protocol/scripts` exists only in `src/`). This task changes nothing under `src/superclaude/skills`, `commands`, `agents`, `hooks` or `templates` (only `src/superclaude/cli/sweep/`). It is repaired by `make sync-dev`, which copies `src/` into the gitignored `.claude/` and stages nothing. `make sync-dev` was not run: the plan's gate accepts the named failure, and running it would rewrite gitignored files this task does not own.
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-gates.log b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-gates.log
new file mode 100644
index 000000000..d14ce1583
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t7-gates.log
@@ -0,0 +1,15 @@
+### uv run pytest tests/sweep tests/asks tests/paid -q -p no:cacheprovider
+..........                                                               [ 99%]
+tests/paid/test_terminal_asks_real.py sssssss                            [100%]
+
+======================= 1390 passed, 8 skipped in 9.18s ========================
+exit=0
+### make lint
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+exit=0
+### uv run ruff format --check src/ tests/
+1247 files already formatted
+exit=0
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 66b54a105..7a2937372 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -664,7 +664,7 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 - `Safe to close` and `Removable` never say `yes`.
 - Remote hosts are never scanned, so every total is a lower bound.
 - During an Orca outage on an exit 0 run, the report states the outage, but the coordinator's short chat reply prints the counts and the path alone.
-- The size limits (1 MiB for a contract, 4 MiB of a transcript tail, 8 MiB of command output) are proposed values. The 8 MiB output limit is checked after a command exits, and the 10 second per-call timeout stops a runaway.
+- The size limits (1 MiB for a contract, 8 MiB of command output) and the transcript read limits below are proposed values. A transcript up to 4 MiB is read whole. A larger one is read back from its end in 1 MiB chunks to the last person's reply, at most 32 MiB per file. A file that reaches that cap without a person's reply is listed in `unknown_rows` and as an unscanned ask source (a `claude project ... scan cap` row), so the scan is not reported as complete. The 8 MiB output limit is checked after a command exits, and the 10 second per-call timeout stops a runaway.
 
 **MCP servers:** none
 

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
