34bbeda96a60a80c91993c993a9affed15ac4079
Review one task for spec compliance.

Task brief: ## Task 7: Add the slo verb to cli.py

Depends on: Task 5

Change `src/superclaude/cli/issue_watch/cli.py`: add `@issue_watch_group.command("slo")` after `status_command` (line 207), with `--json` and the shared `_config_option`, built like `status_command`: `_load_config(config_path, platform=False)`, `cycle.SystemClock().now()`, `cycle.slo_report(FileStore(config.state_dir), audit.AuditLog(config.state_dir), now)`, `StoreError` printed as `issue-watch: <reason>` on stderr with exit 6 (`_EXIT_STORE`), config errors exit 2 through `_load_config`. Add a text printer next to `_print_status` (line 152) that prints each of the four numbers on its own line (a missing share or p95 prints `none`), then the evidence line, the number of lines read, skipped lines, the files read and the oldest line time. The verb exits 0 whenever it could compute the report: it is an operator report and not an alert sink, so a poller's use of `status` exit codes is unaffected. Update the group docstring (line 103) and its example list to mention `slo`, and the module docstring (line 3) so it names the verb. Do not add business logic to `cli.py`.

Acceptance criteria (ids added):
T7.AC1: `superclaude issue-watch slo --config <file>` prints the four numbers and the evidence lines; `--json` prints the `slo_report` dict with sorted keys.
T7.AC2: Exit codes: 0 on a computed report, 2 for an invalid configuration (nothing else touched), 6 for a missing, invalid or unreadable store.
T7.AC3: The verb never takes the lock, never writes any file, and creates no audit file when none exists (same property `status` has, tested by `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` in `tests/issue_watch/test_cli.py`).
T7.AC4: `src/superclaude/cli/main.py` (registration at lines 577 and 579) needs no edit, because the verb joins the existing group.
T7.AC5: `cli.py` still never imports `subprocess` (rule at the top of the module and `tests/issue_watch/test_no_shell.py`).
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 34bbeda96a60a80c91993c993a9affed15ac4079
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index 72f6bea7b..738f28cf9 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -2,7 +2,9 @@
 
 Part 1: the group, the shared ``--config`` option, ``build_deps`` and the verbs
 ``once``, ``status``, ``check-config`` and ``init-state``. Part 2: ``reset``
-(design 4.1, DF-03, DF-04, DF-57). This module only
+(design 4.1, DF-03, DF-04, DF-57). Part 3: the read-only ``slo`` verb, which
+prints the four service-level numbers of every audit file (design 10.3, issue
+820). This module only
 sequences calls into the package and maps results to exit codes; it holds no
 business logic and never imports ``subprocess`` (every command runs through
 ``runner.SubprocessRunner``). It never catches ``SystemExit`` or
@@ -102,7 +104,7 @@ def _load_config(config_path: Path, *, platform: bool = True) -> cycle.Config:
 def issue_watch_group():
     """Poll GitHub for approved issues and start one Orca claim session each.
 
-    Run `once` from a timer. `status` and `check-config` are read-only;
+    Run `once` from a timer. `status`, `slo` and `check-config` are read-only;
     `init-state` creates the state directory; `reset` forfeits a guarantee.
 
     Examples:
@@ -112,6 +114,7 @@ def issue_watch_group():
         superclaude issue-watch init-state
         superclaude issue-watch once --dry-run
         superclaude issue-watch status --json
+        superclaude issue-watch slo --json
     """
 
 
@@ -226,6 +229,54 @@ def status_command(as_json: bool, config_path: Path) -> None:
     )
 
 
+def _print_slo(report: dict) -> None:
+    """The text form of ``slo``: one ``key: value`` line per report key (design 10.3)."""
+
+    def number(value: float | None, spec: str) -> str:
+        return "none" if value is None else format(value, spec)
+
+    click.echo(
+        f"approval_to_launch_p95_s: {number(report['approval_to_launch_p95_s'], 'g')}"
+    )
+    click.echo(f"cycle_exit0_share: {number(report['cycle_exit0_share'], '.4f')}")
+    click.echo(
+        "claimed_within_lease_share: "
+        f"{number(report['claimed_within_lease_share'], '.4f')}"
+    )
+    click.echo(f"stale_count: {report['stale_count']}")
+    click.echo(f"window_days: {report['window_days']}")
+    click.echo(f"evidence: {report['evidence']}")
+    click.echo(f"lines_read: {report['lines_read']}")
+    click.echo(f"skipped_lines: {report['skipped_lines']}")
+    click.echo(f"files_read: {', '.join(report['files_read']) or 'none'}")
+    click.echo(f"oldest_line_ts: {report['oldest_line_ts'] or 'none'}")
+    click.echo(f"read_error: {report['read_error'] or 'none'}")
+
+
+@issue_watch_group.command("slo")
+@click.option("--json", "as_json", is_flag=True, help="Print the report as JSON.")
+@_config_option
+def slo_command(as_json: bool, config_path: Path) -> None:
+    """Report the four service-level numbers over every audit file (read-only).
+
+    Exit 0 whenever the report could be computed (it is a report, not an alert);
+    2 for an invalid configuration; 6 for an unreadable or missing store.
+    """
+    config = _load_config(config_path, platform=False)
+    clock = cycle.SystemClock()
+    try:
+        report = cycle.slo_report(
+            FileStore(config.state_dir), audit.AuditLog(config.state_dir), clock.now()
+        )
+    except StoreError as exc:
+        click.echo(f"issue-watch: {exc.reason}", err=True)
+        sys.exit(_EXIT_STORE)
+    if as_json:
+        click.echo(json.dumps(report, indent=2, sort_keys=True))
+    else:
+        _print_slo(report)
+
+
 @issue_watch_group.command("check-config")
 @click.option(
     "--roles",


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbols not in the diff: the group `issue_watch_group` is imported and registered by src/superclaude/cli/main.py:577-579 (`from superclaude.cli.issue_watch.cli import issue_watch_group`, `main.add_command(issue_watch_group, name="issue-watch")`); a new verb joins the group and needs no edit there. The verb list is pinned by tests/issue_watch/test_cli.py:56 (EXPECTED_COMMANDS) and :290-294 (test_the_group_lists_exactly_the_six_commands__df06): these are Task 8's work in the plan, not this task's. The help-example test tests/issue_watch/test_cli.py:304-314 compares only the first four example lines and still passes.
Orchestrator checks: ruff check and ruff format are clean for cli.py. tests/issue_watch/test_cli.py, test_no_shell.py and test_module_boundaries.py: 299 passed, 1 failed; the one failure is test_the_group_lists_exactly_the_six_commands__df06, which now sees seven verbs (expected: the plan's Task 8 changes it). Smoke run through CliRunner (script /tmp/impl820/smoke7.py) on a fixture state directory with a seeded store and five audit files: `slo --config <file>` exits 0 and prints eleven key: value lines (evidence: complete, lines_read: 40, files_read: all five names); `slo --json` exits 0 with the eleven keys of cycle.slo_report; the state directory listing is the same before and after; a state directory with no store gives `issue-watch: store_missing` on stderr and exit 6; a missing config file gives the config_invalid fallback and exit 2. The numbers print as none in the smoke run only because the fixture lines are older than 7 days against the real clock.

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
