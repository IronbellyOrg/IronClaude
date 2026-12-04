4b2e6f2ad67f75736fb278a9e397bacf7c8f879b
Review one task for spec compliance.

Task brief: ## Task 10: Replace the manual snippet in the setup runbook and add the review procedure

Depends on: Task 9

Change `docs/designs/issue-watcher-setup.md`. Section 10.5 "The SLO numbers" (line 585 on) tells the operator to run an inline Python snippet that reads `audit.jsonl.4` to `audit.jsonl` and calls `cycle.slo_numbers`: replace the snippet with the command `superclaude issue-watch slo` (and `--json`), say what each printed field means, what the `evidence` word means (B-1: `complete`: every audit file that exists was read from its start; `limited`: the budget cut the window, so the numbers cover only the newest lines; `missing`: no audit file was read; `error`: the audit files could not be read), and what the exit codes mean. Add a short "Seven-day review (FU-10)" procedure after it: wait until the watcher has been live for seven days, run the command, record the printed block as an issue comment on issue 820 or as a ledger line, and take the keep-or-switch-off decision from the owner in chat; state that who posts the numbers and the first live enable date are open owner decisions and name the live-test record `docs/designs/issue-watcher-live-test.md` as the place where the enable date will be known once U5, U9 and U11 have run. Update the FU-10 row of the follow-up table (line 888) to point at the command, and any other line of the runbook that mentions the snippet.

Acceptance criteria (ids added):
T10.AC1: No inline Python snippet that calls `cycle.slo_numbers` remains in the runbook, and the text no longer says the function "has no command".
T10.AC2: The documented fields, evidence words and exit codes match the output and the exit codes of the verb of Task 7 (checked by running it against a fixture state directory built the way `tests/issue_watch/test_cli.py` builds one).
T10.AC3: The runbook says that the review is a person's comment or ledger line and that the owner decides in chat, and does not claim that the watcher is live or that an enable date exists.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 4b2e6f2ad67f75736fb278a9e397bacf7c8f879b
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index ee5ab931d..d3ce03d6f 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -584,28 +584,48 @@ Dry runs never count as completed cycles, so `status` reflects real cycles only.
 
 ### 10.5 The SLO numbers
 
-The design defines four service numbers: the 95th percentile of the time from approval to launch, the share of cycles in the last 7 days that ended with exit 0, the share of launched entries that were claimed within the 60-minute lease, and the count of stale entries. The function that computes them, `cycle.slo_numbers`, has no command. To call it, run this from a checkout of the repository, or with the Python that has `superclaude` installed in place of `uv run python`. Replace the path with your `state_dir`:
+The design defines four service numbers: the 95th percentile of the time from approval to launch, the share of cycles in the last 7 days that ended with exit 0, the share of launched entries that were claimed within the 60-minute lease, and the count of stale entries. The command `superclaude issue-watch slo` prints them, with a word that says how complete the evidence was. Like `status`, it reads local files only: `dispatch.json` and every audit file, `audit.jsonl` and `audit.jsonl.1` to `.4`, up to about 26 MiB in total. It takes no lock, writes nothing, creates no audit file and calls neither GitHub nor Orca. It is a report and not an alert: it exits 0 whenever it could compute the numbers (also when a number has no samples), 2 when the configuration file is invalid and 6 when the store is missing or cannot be read.
 
 ```bash
-uv run python -I - ~/.local/state/superclaude/issue-watch <<'PY'
-import json
-import sys
-from pathlib import Path
+superclaude issue-watch slo
+superclaude issue-watch slo --json
+superclaude issue-watch slo --config <path to another repository's config>
+```
 
-from superclaude.cli.issue_watch import cycle, record
+The text form prints one `key: value` line per field, in the order below; `--json` prints the same keys sorted by name. A number with no samples prints `none` (`null` in JSON).
 
-state = Path(sys.argv[1])
-lines = []
-for name in ("audit.jsonl.4", "audit.jsonl.3", "audit.jsonl.2", "audit.jsonl.1", "audit.jsonl"):
-    path = state / name
-    if path.exists():
-        lines += [json.loads(t) for t in path.read_text().splitlines() if t.strip()]
-doc = record.FileStore(state).load()
-print(cycle.slo_numbers(lines, doc, cycle.SystemClock().now()))
-PY
-```
+| Field | Meaning |
+|---|---|
+| `approval_to_launch_p95_s` | The 95th percentile (nearest rank) of the seconds from approval to the `launched` line, over every launched line that was read |
+| `cycle_exit0_share` | The share of counted cycles in the last 7 days that ended with exit 0. Cycles that ended `disabled` or `not_enabled`, and dry-run lines, are left out |
+| `claimed_within_lease_share` | The share of launched entries whose `claimed` line came before the 60-minute lease ended, over every launched line that was read. A launch whose lease still runs is not counted yet. Dry-run lines count toward none of the first three fields |
+| `stale_count` | From the store: entries that are `unknown`, or `abandoned` with the reason `pending_orphan`, and older than 24 hours (the `stale` list of `status`) |
+| `window_days` | `7`. The window of `cycle_exit0_share` only |
+| `evidence` | How complete the audit evidence was; the four words are below |
+| `lines_read` | The number of audit lines read and parsed |
+| `skipped_lines` | The number of complete lines that were damaged and left out |
+| `files_read` | The audit files from which at least one byte was read, oldest first |
+| `oldest_line_ts` | The earliest time on a line that was read, or `none` |
+| `read_error` | `audit_unreadable` when an audit file could not be read, else `none` |
+
+The `evidence` word:
+
+- `complete`: every audit file that exists was read from its start.
+- `limited`: the size budget cut a file before its start, so the numbers cover only the newest lines that were read.
+- `missing`: no audit file was read. The three audit numbers print `none`; `stale_count` still comes from the store.
+- `error`: an audit file could not be read (`read_error` says so). The numbers cover only the lines read before the failure.
+
+Read `evidence` before you read a number: a week of numbers needs `complete`.
+
+### 10.6 Seven-day review (FU-10)
+
+Wait until the watcher has been live for seven days. Then:
+
+- Run `superclaude issue-watch slo` (or with `--json`). If `evidence` is not `complete`, say so in the review and do not read the numbers as the whole week.
+- Record the printed block as an issue comment on issue 820, or as a ledger line. A person writes it: neither the watcher nor this command posts anything.
+- Take the decision to keep the watcher on or to switch it off from the owner, in chat.
 
-It prints `approval_to_launch_p95_s`, `cycle_exit0_share`, `claimed_within_lease_share` and `stale_count`; the first three are `None` when there are no samples. Dry-run lines count toward none of the first three, and cycles that ended `disabled` or `not_enabled` are left out of the second. Review the numbers after the first 7 days live (follow-up FU-10).
+Who posts the numbers and the first live enable date are open owner decisions, and this runbook fixes neither. The live-test record `docs/designs/issue-watcher-live-test.md` is where the enable date will be known, once its steps U5, U9 and U11, which have not been run, have run.
 
 ## 11. Recovery
 
@@ -885,7 +905,7 @@ None of these is built by this work.
 | FU-7 | Track the nine revisit conditions of section 15.2 | Ongoing |
 | FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is still open, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
 | FU-9 | The role check itself is built (issue 753, section 3). What is left: confirm that the token every watcher host uses can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential on 2026-12-03; section 3.6) | Before `approver_roles` is set to `"on"` on a host (`check-config --roles` reads `readable`) |
-| FU-10 | SLO review with `cycle.slo_numbers` (section 10.5) | After 7 days live |
+| FU-10 | SLO review with `superclaude issue-watch slo` (sections 10.5 and 10.6) | After 7 days live |
 | FU-11 | A size bound or pruning rule for finished entries, which are never removed and grow by about 2,200 a year at the day cap | When the store is above 1 MiB |
 | FU-12 | Replace the network-filesystem deny-list for `state_dir` with an allow-list of local filesystem types | When per-host facts are gathered |
 


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes one document, docs/designs/issue-watcher-setup.md. No code symbol changed. The command it documents is `superclaude issue-watch slo` (src/superclaude/cli/issue_watch/cli.py:256, printer _print_slo at cli.py:232), the report is cycle.slo_report (cycle.py:2393).
Orchestrator checks (AC2): the order of the fields in the new table of section 10.5 equals the order in which _print_slo prints them (eleven keys, window_days after stale_count, read_error last). A run of the real verb through CliRunner on a fixture state directory built with the test helpers (script /tmp/impl820/smoke7.py) printed exactly those keys, exit 0, and `evidence: complete` for five audit files; a state directory with no store gave `issue-watch: store_missing` and exit 6; a missing config file gave the config_invalid fallback and exit 2; the state directory was unchanged by the run. tests/issue_watch/test_cli.py (test_slo_text_prints_one_key_value_line_per_field and the exit-code tests) pin the same text, keys and exit codes.
The one other inline `uv run python -I` snippet in the file (line 305) belongs to a different procedure (the shadow-run check) and does not call cycle.slo_numbers; it is not part of this task.
Later plan task 11 adds the DEFERRED wording to the FU-10 row and a "Deferred" paragraph after section 10.6; it is not expected in this task.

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
