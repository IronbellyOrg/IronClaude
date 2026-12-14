50d6600da153b5fd32ab249b9555006b7fbf1ef6
Review one task for spec compliance.

Task brief: ## Task 13: Document the new keys in the design document

Depends on: Task 12

Edit `docs/designs/issue-watcher.md` section 10.2 (line 742). In the `status --json` field table (rows at lines 750 to 758) add rows `last_discovery` and `skip_counts` with their object fields and the source (the one audit tail read through `cycle._status_tail`), and an `approver_roles_warning` row if the table lacks one. Update the sentence in the section's first paragraph that names the audit tail read so it says one read feeds the streak, the retry reasons, the roles warning and the two new objects. Do not edit the SLO sections.

Covers: REQ-1105008

Acceptance criteria:
- T13.AC1: The field table lists all twelve keys and names the single shared audit tail read.
- T13.AC2: The section still states that status reads local files only, takes no lock, writes nothing and calls neither GitHub nor Orca, and that the read budget is at most 256 KiB across the two files.
- T13.AC3: The SLO sections of that document are unchanged.
- T13.AC4: Before the pull request, `make sync-dev` is run (its output under `.claude/` is gitignored and never staged), then the full `uv run pytest`, `make lint` and `make verify-sync` all pass. (review finding M3)
(AC ids: T13.AC1, T13.AC2, T13.AC3, T13.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 50d6600da153b5fd32ab249b9555006b7fbf1ef6
Diff against the start snapshot: 
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 4d29e0608..d16de2891 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -741,7 +741,7 @@ Stderr fallback (`audit.stderr_fallback(reason, exit)`): one JSON line with `kin
 
 ### 10.2 `status` output
 
-`status` reads local files only, with plain `open(..., "rb")` (no lock, no write): `dispatch.json`, the `DISABLED` mtime, the kept launch prompts beside the store, and the tail of `audit.jsonl` (and `audit.jsonl.1` with the remaining budget) through `AuditLog.read_tail`, at most 256 KiB in total (`STATUS_TAIL_BYTES`). The audit read creates, renames and touches no file. Exit 0 when healthy and no alert; 1 when unhealthy (age above 900 s or never completed) or when three bad cycles ended in a row; 2 when the configuration is invalid; 6 when the store is unreadable. Exits 2 and 6 are unchanged: the store is read first, so exit 6 wins over the audit rule.
+`status` reads local files only, with plain `open(..., "rb")` (no lock, no write): `dispatch.json`, the `DISABLED` mtime, the kept launch prompts beside the store, and the tail of `audit.jsonl` (and `audit.jsonl.1` with the remaining budget), at most 256 KiB in total (`STATUS_TAIL_BYTES`). The tail is read once, by `cycle._status_tail` through `AuditLog.read_tail`, and that one read feeds `cycle_streak`, the retry reasons, `approver_roles_warning` and the two objects `last_discovery` and `skip_counts`. `status` calls neither GitHub nor Orca. The audit read creates, renames and touches no file. Exit 0 when healthy and no alert; 1 when unhealthy (age above 900 s or never completed) or when three bad cycles ended in a row; 2 when the configuration is invalid; 6 when the store is unreadable. Exits 2 and 6 are unchanged: the store is read first, so exit 6 wins over the audit rule.
 
 `status --json` fields:
 
@@ -756,6 +756,9 @@ Stderr fallback (`audit.stderr_fallback(reason, exit)`): one JSON line with `kin
 | `stale` | list of `{issue, state, last_reason, updated_at}` | `unknown` or `abandoned` `pending_orphan` older than 24 h |
 | `retry` | list of `{issue, operation_id, cwd, argv, retry_state, retry_at, retry_reason}` | `unknown` entries with an `operation_id` and a stored launch directory |
 | `cycle_streak` | object: `count` (0 to 3), `alert` (bool), `last_bad_reason` (an audit reason, `unknown_reason` or null), `window_complete` (bool), `skipped_lines` (int), `unknown_exits` (int), `evidence` (`complete`, `error`, `missing`, `limited` or `short`) and, only after a read error, `read_error` (`audit_unreadable`) | the audit tail, through `cycle.cycle_streak` |
+| `approver_roles_warning` | object (`role_read_kind`, `wait_s`) or null | the newest `approver_roles_unreadable` warning of the last cycle in the audit tail, through `cycle._roles_warning` |
+| `last_discovery` | object: `count` (int or null), `sample` (`latest`, `previous` or `unknown`), `warning` (bool or null; true when `count` is `DISCOVERY_WARN`, 80, or more) and `evidence` (`error`, `missing`, `partial`, `limited` or `complete`) | the newest valid `discovery_count` of a real `cycle` line in the audit tail, through `cycle._tail_facts` |
+| `skip_counts` | object: `by_reason` (reason -> int, or null when no audit file was read), `evidence` (as above) and `ignored_lines` (int) | the real `decision` lines of the audit tail whose reason is of kind `skip` in `audit.REASON_TABLE`, through `cycle._tail_facts` |
 
 `retry[].argv` is the original 12-element launch argv with `--retry-launch <operation_id>` inserted before `--json`, rebuilt from the entry, `ORCA_AGENT` and `build_claim_prompt(issue)`; the text form prints it with `shlex.join`. This follows `orca agent launch --help` ("re-issue the same command ... with --retry-launch"), which differs from the spec's shorter form (section 3, C20). The `<orca>` element is the first `_ORCA_CLIS` name on PATH, resolved with `shutil.which` and no probe, so `status` stays read-only.

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task changes only prose and a table in docs/designs/issue-watcher.md (section 10.2) and no code symbol. Gate logs for the last acceptance criterion are in .dev/tasks/to-do/TASK-WF-designSpec-20261211-194345/artifacts/: t13-sync.log (make sync-dev, exit 0), t13-lint.log (make lint, exit 0), t13-verify.log (make verify-sync, exit 0) and t13-full.log (full uv run pytest: 34845 passed, 3 failed). The three failed tests are tests/cli/eval/test_claude_process_adapter.py (two: `python -m ruff` finds no ruff module in the venv, line 1276) and tests/skills/test_api_error_recovery_run.py (one: the `claude` binary is not found by the test shell, line 1283). None of the three files is touched by this plan.
Update after the first review: the full-suite gate was rerun after installing the pinned ruff 0.15.20 into the venv. Logs t13b-sync.log, t13b-lint.log, t13b-verify.log, t13b-format.log and t13b-full.log in the same artifacts folder: all exit 0, and the full suite shows 34848 passed with no failure (t13b-full.log line 1317 and 1318). The earlier failure log t13-full.log is kept as history.
Delta diff from the previous reviewed tree (empty on the first review): Environment-only fix after review r1-1: the pinned ruff 0.15.20 was installed into the venv; no tracked file changed since the reviewed tree. Second gate logs: .dev/tasks/to-do/TASK-WF-designSpec-20261211-194345/artifacts/t13b-sync.log, t13b-lint.log, t13b-verify.log, t13b-format.log (all exit 0) and t13b-full.log (full uv run pytest: 34848 passed, 0 failed, exit 0).
Earlier blocking findings of this start (empty on the first review): F13.1 sev=blocking trigger=B1 ac=T13.AC4 at=.dev/tasks/to-do/TASK-WF-designSpec-20261211-194345/artifacts/t13-full.log:1336 anchor="then the full `uv run pytest`, `make lint` and `make verify-sync` all pass" chk=y,n,n,n family=ac4-env-fail fix=get the venv to a state where `python -m ruff` and the `claude` binary resolve and re-run the full suite, or have the owner rule that these three environment failures are accepted covers="the full `uv run pytest` ... all pass" first=start origin=new: the gate log records 3 failed tests. Their causes are environmental ("No module named ruff"; "claude: not found") and not caused by this diff.
Saved-probe re-check hit locations (may be empty): 1317:==== 34848 passed, 70 skipped, 2 xfailed, 9 warnings in 1957.81s (0:32:37) =====
1318:pytest exit=0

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
