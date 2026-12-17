2daaf344941f0e03542fdb2034f6cb1fff2c1af6
Review one task for spec compliance.

Task brief: ## Task 12: Document the new fields in the runbook

Depends on: Task 11

Edit `docs/designs/issue-watcher-setup.md` (design section 7 of `./source.md`). In section 10.4 (line 679; find each place in this task by its heading or the quoted sentence, because the rows it inserts move the later line numbers, review finding M8): add table rows `last_discovery` and `skip_counts` with the field meanings of design section 3.2 (count, `latest`/`previous`/`unknown` sample, warning at the `DISCOVERY_WARN` threshold of 80, `by_reason`, `evidence`, `ignored_lines`); add the missing `approver_roles_warning` row (the table has nine rows and omits it); replace the sentence "The text form prints the same facts, one per line" (line 695) with one that names the two new lines and shows the text sample. Also in 10.4 add short statements of: the counting window (the retained tail, at most 256 KiB across `audit.jsonl` and `audit.jsonl.1`, its time span varies with log volume, `.2` to `.4` are never read); occurrences, not unique issues; counts are recorded skip-decision occurrences; dry runs are excluded; which decision lines count (kind `skip` in the reason table; `operator_reset`, launch outcomes and warnings do not) and that a new skip reason is counted automatically; the five evidence tokens in order (`error`, `missing`, `partial`, `limited`, `complete`) with `limited` the usual reading once `audit.jsonl` passes 256 KiB, `partial` for damaged, rejected or torn input (one torn fragment at the end of `audit.jsonl.1` can keep it on until `audit.jsonl` grows past 256 KiB), `complete` meaning the read window only and not that every skip was recorded (to look for lost lines, check the stderr fallback lines as the `stderr_fallback_seen` check of `cycle.shadow_acceptance` does); a null count and null breakdown for `missing`, never 0; that `status` takes no lock, so during a cycle write the counts can include that cycle's decisions while `last_discovery` still shows the previous cycle's count; and that `retry[].retry_reason` still takes the newest skip including dry runs while the new counts exclude dry runs. In section 10.3 (line 657) add that the `cycle` line's `discovery_count` is the sample `status` shows, the `discovery_count` warning line is written only at 80 or more, and `status` counts `decision` lines from this log. In section 10.1 add one sentence that the discovery warning and the skip counts never change an exit code. In section 12 add one bullet beside the bullet at line 862 that the 80 warning and the skip counts are informational, never change the exit code and never remove the trigger label. Do not edit sections 10.5, 10.6, the approval material, the exit 4 bullet of 10.1 that tells operators to remove the trigger label, or the label rule and command in section 13.

Covers: REQ-1105008, REQ-1105007

Acceptance criteria:
- T12.AC1: The runbook documents the added fields, the text output, the counting window and the missing-evidence behaviour exactly as built in Tasks 5 to 8, with no statement the code does not support.
- T12.AC2: Section 10.4 lists all twelve `status --json` keys, including the previously missing `approver_roles_warning`.
- T12.AC3: The lines about removing the trigger label from claimed issues (section 10.1 exit 4 bullet, section 13 label rule and its command) are unchanged, and the new text says the counts never remove the trigger label.
- T12.AC4: No tracked file under `.claude/` is changed; the sync check is left to the last task. (review finding M3)
(AC ids: T12.AC1, T12.AC2, T12.AC3, T12.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 2daaf344941f0e03542fdb2034f6cb1fff2c1af6
Diff against the start snapshot: 
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index a91de411b..6bf34d5fd 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -554,6 +554,8 @@ While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have pa
 | 7 | An entry was written `failed`, `unknown` or `abandoned` (`spawn_error`) in this cycle, or the one replay of an `unknown` launch did not end in a started session | `prompt_invalid`, `revalidation_transient`, `launch_unknown`, `spawn_error`, `retry_unknown`, `retry_refused`, `retry_protocol_fault`, `retry_spawn_error` |
 | 75 | The lock is held by another process, or the lock file was replaced. `reset` also uses it | `lock_held` |
 
+The `discovery_count` warning and the skip counts that `status` shows (section 10.4) are information: they never change an exit code.
+
 What to do for each:
 
 - **0.** Nothing. For `disabled` see section 9, for `not_enabled` see section 8.6.
@@ -676,6 +678,8 @@ Three facts help when you read it:
 - A cycle looks at 10 candidates at most and launches at most one issue.
 - When the audit file cannot be written, or a failure happens before the state directory is known, the same facts go to stderr as one JSON line with `kind`, `ts`, `host`, `exit` and `reason`. `reset` also writes that line for the usage errors it finds before it reads the configuration.
 
+`status` reads this log too (section 10.4). The `discovery_count` of a `cycle` line is the sample that `status` shows as `last_discovery.count`. The `discovery_count` warning line is written only when a cycle finds 80 or more issues, so its absence does not mean that no count was recorded. `status` counts the `decision` lines of this log in `skip_counts`.
+
 ### 10.4 The status command
 
 `superclaude issue-watch status` reads local files only: `dispatch.json`, the `DISABLED` file and the tail of the audit log (the last 256 KiB of `audit.jsonl` and `audit.jsonl.1`). It takes no lock, writes nothing and calls neither GitHub nor Orca. It exits 0 when healthy, 1 when unhealthy (the last completed cycle is more than 900 seconds old, or there is none) or when three bad cycles ended in a row (exit 3, 4, 5, 6 or 7 with no completed cycle between them; section 12), 2 when the configuration file is invalid and 6 when the store cannot be read. `superclaude issue-watch status --json` prints these fields:
@@ -691,8 +695,27 @@ Three facts help when you read it:
 | `stale` | list of `{issue, state, last_reason, updated_at}` | `unknown` entries, and `abandoned` entries with the reason `pending_orphan`, that are older than 24 hours |
 | `retry` | list of `{issue, operation_id, cwd, argv, retry_state, retry_at, retry_reason}` | `unknown` entries that carry an operation id and a directory, with the command to retry them by hand while the retry gate is closed and the retry is not closed (section 11.4). `retry_state` is `pending` (a replay is allowed and the gate is open), `closed` (the one retry was used or closed) or `not_possible`. `retry_at` is the UTC time the retry was closed, else null. `retry_reason`: for `not_possible`, why no replay is possible (`retry_id_unusable`, `retry_no_prompt`, `retry_context_changed` or `retry_too_old`), or `gate_closed` when the entry could be replayed but the gate is closed; for `closed`, the entry's last reason; for `pending`, the issue's last skip reason in the audit tail, or null. `argv` is null once the retry is closed, while the gate is open, and when no valid claim prompt was recorded |
 | `cycle_streak` | object | The three-bad-cycles rule: `count` (0 to 3), `alert` (bool), `last_bad_reason`, `window_complete`, `skipped_lines`, `unknown_exits`, `evidence` (`complete`, `error`, `missing`, `limited` or `short`) and, only after a read error, `read_error` |
+| `approver_roles_warning` | object or null | The newest `approver_roles_unreadable` warning of the last cycle in the audit tail: `role_read_kind` and `wait_s` (seconds; each is null when the warning line has no usable value). Null when that cycle wrote none. A warning with no `cycle` line after it belongs to a cycle that is still running |
+| `last_discovery` | object | The discovery count in the audit tail: `count` (int or null: the `discovery_count` of the newest real `cycle` line that has a valid one; null when there is none, and when no audit file was read), `sample` (`latest`: the newest real `cycle` line carries that count; `previous`: a newer real `cycle` line has no valid count, so the number is from an older cycle; `unknown`: there is no count), `warning` (bool or null: true when `count` is 80 or more, the `DISCOVERY_WARN` threshold; null when `count` is null) and `evidence` (below). Dry-run `cycle` lines are ignored |
+| `skip_counts` | object | Skip decisions in the audit tail: `by_reason` (object of reason code to number of recorded decisions, in reason order; `{}` when the tail was read and holds none; null when no audit file was read), `evidence` (the same token as in `last_discovery`) and `ignored_lines` (int: the lines the reader could not use, plus the `decision` and `cycle` lines these two objects rejected as malformed; a torn fragment at the end of a file is not counted) |
+
+Dry runs never count as completed cycles, so `status` reflects real cycles only. The text form prints the same facts, one per line, and the retry commands under `retry:`. Two of its lines are new, `last discovery:` and `skips in audit tail:`, printed after the roles line and before `counts:`. The evidence tag is left off when the evidence is `complete`, and the skips line adds `; ignored lines: <n>` to it when `ignored_lines` is above 0:
+
+```text
+last discovery: 85 (warning: 80 or more) [evidence: limited]
+skips in audit tail: day_cap=2, not_approved=14 [evidence: limited]
+```
+
+With `previous` the first line reads `last discovery: 85, previous sample`; with no count or no audit file it reads `last discovery: unknown`, and the skips line reads `skips in audit tail: unknown` when no audit file was read and `none` when the tail was read and holds no skip decision.
+
+How to read the two new objects:
 
-Dry runs never count as completed cycles, so `status` reflects real cycles only. The text form prints the same facts, one per line, and the retry commands under `retry:`.
+- **The window.** They count only the retained tail: at most 256 KiB across `audit.jsonl` and `audit.jsonl.1`. How much time that covers depends on how much the log grows. `audit.jsonl.2` to `.4` are never read.
+- **What is counted.** `by_reason` counts recorded skip-decision occurrences, not different issues: an issue skipped in 20 cycles adds 20. Dry-run decisions are not counted. A `decision` line counts when its reason is of kind `skip` in the reason table (section 10.2); `operator_reset`, the launch outcomes and the warnings do not. A skip reason added to the table later is counted without any change to `status`. A decision line with a missing or unknown reason, a reason that is not text, an issue that is not a positive number or a `dry_run` that is not true or false is not counted and adds to `ignored_lines`.
+- **The evidence token** is the first that applies, in this order: `error` (the read failed; the numbers read before the failure are kept and tagged `error`, and `cycle_streak.read_error` shows the cause), `missing` (no audit file was read), `partial` (the reader skipped damaged lines, the two objects rejected lines, or a file read ends in a torn fragment; one torn fragment at the end of `audit.jsonl.1` can keep `partial` on until `audit.jsonl` grows past 256 KiB), `limited` (the 256 KiB budget cut the window; this is the usual reading once `audit.jsonl` passes 256 KiB) and `complete`. `complete` describes the read window only. It does not say that every skip was recorded: a decision line that could not be written is not in the log. To look for lost lines, check the cron log for the stderr fallback lines (section 10.3), as the `stderr_fallback_seen` check of `cycle.shadow_acceptance` does.
+- **Missing is not zero.** With no audit file read, `count`, `warning` and `by_reason` are null, never 0, and the text form says `unknown`.
+- **No lock.** `status` takes none, so while a cycle is writing, the counts can already include that cycle's decision lines while `last_discovery` still shows the previous cycle's count, because the `cycle` line is written last (section 10.3).
+- **Retry reasons.** `retry[].retry_reason` of a `pending` entry still takes the newest skip decision of that issue in the tail, dry runs included. The new counts leave dry runs out.
 
 ### 10.5 The SLO numbers
 
@@ -860,6 +883,7 @@ out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $o
 - How `status` counts a cycle in the audit log. Only a cycle that ended exit 0 with the reason `cycle_complete` is good and clears a run. Exit 0 with any other reason (`disabled`, `not_enabled`) is neutral, so a planned stop cannot clear an alert. Exits 3, 4, 5, 6 and 7 are bad. Exits 1, 2 and 75 are neutral by default: exit 2 can hide a 3 or 4 of the same cycle, because a cycle writes one exit and exit 2 outranks both, and the owner may add 2 to the bad set (`ALERT_EXITS`). A dry run is neutral. A line that is damaged is counted and skipped in `status --json` as `skipped_lines`, and never changes the exit.
 - The poller must run `status` at least once per cycle period (5 minutes here). The rule is level-triggered and `status` keeps nothing: one completed cycle clears a run of bad cycles, so a slower poller can miss an alert that a later good cycle already cleared. A cleared run is not shown anywhere (owner decision OQ-I1: documented only).
 - Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
+- The discovery warning (`last_discovery.warning`, true at 80 or more) and the skip counts (`skip_counts`) are information only. They never change the exit code of `status`, never raise either alert rule and never remove the trigger label from an issue.
 - Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
 - Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
 - Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task changes only prose and tables in docs/designs/issue-watcher-setup.md and no code symbol. The only reader of that file in the tests is tests/docs/test_watcher_runbook_unified.py (8 passed, see the task log). The statements it adds describe the production code of cycle.py (`status_report`, `_tail_facts`, `_tail_evidence`, `_discovery_sample`, `_skip_counts`, `_roles_warning`, `_last_skip_reasons`, `DISCOVERY_WARN`, `shadow_acceptance`) and cli.py (`_print_status`, `_evidence_tag`) and audit.py (`REASON_TABLE`) as built in Tasks 1 to 10; verify each statement against those.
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
