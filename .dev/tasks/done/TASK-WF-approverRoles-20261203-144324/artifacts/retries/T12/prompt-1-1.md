2c8f9863b3baf3f88b1b44af1f0cbcbc8efbc577
Review one task for spec compliance.

Task brief: ## Task 12: Print the same roster and launch-account lines in the first run

Depends on: Task 11

Edit `src/superclaude/cli/issue_watch/first_run.py` and `tests/issue_watch/test_first_run.py`. Source sections: FR-017, FR-023, DD-9, DD-12, part 3 (R2-06); T-CFGCMD.

At the config step (about lines 230-245) keep `cycle.validate_setup(config)` and replace the inline launch-account test and the count line by `cycle.roster_report(config, static_ids, runner, <timeout>, read=config.approver_roles)` using the `runner` the function already holds, appending exactly the lines it returns to the report `lines` list. The first run creates no new file and makes no role read when the key is off.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T12.AC1: With the rule off, the first-run report differs from today's in exactly these lines and no others: the count line now reads `approvers_file static_ids: <n>`, the new `approver_roles: off` line is present, and the launch-account warning carries its path; no role read occurs (empty-script `FakeRunner` records none).
T12.AC2: With the rule on, the report contains the roster line and the gains and loses lines from a scripted roster reply, and `warning: approver_is_launch_account (static_list)` when the launch account is hand-listed.
T12.AC3: `grep -rn approver_is_launch_account src/superclaude/cli/issue_watch` finds the warning text only inside `roster_report` in `cycle.py`, and the mention in the `first_run.py` module docstring is updated or removed.
T12.AC4: Every existing test in `tests/issue_watch/test_first_run.py` passes after updating only the wording lines named above.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 2c8f9863b3baf3f88b1b44af1f0cbcbc8efbc577
Diff against the start snapshot: (reviewed tree d446cb9f304c8e732f761e65bccb2a778f54c37b; touched files: src/superclaude/cli/issue_watch/first_run.py, tests/issue_watch/test_first_run.py)
diff --git a/src/superclaude/cli/issue_watch/first_run.py b/src/superclaude/cli/issue_watch/first_run.py
index 5f2b800e2..2b5a241cd 100644
--- a/src/superclaude/cli/issue_watch/first_run.py
+++ b/src/superclaude/cli/issue_watch/first_run.py
@@ -17,7 +17,7 @@ When every step passes the config is rewritten with ``enabled: true`` (an atomic
 keeps mode 600). When one fails the config stays ``enabled: false``. Either way a short report is
 written to ``<state dir>/first-run.txt``: the result line, the ship gate (``GOVERNED_LEVELS_ALLOWED``
 of ``launch.py``: closed means only Pipeline None launches), the check of the ``Approved`` field and
-``warning: approver_is_launch_account`` when the approvers file holds the launch account.
+the approver lines of ``cycle.roster_report`` (the same lines ``check-config`` prints).
 
 It is idempotent: a repository whose config is already enabled is left alone and runs no check.
 Nothing here runs a process itself: the dry-run cycles take their dependencies from the caller's
@@ -231,7 +231,7 @@ def first_run(
     try:
         cycle.check_platform()
         config = cycle.load_config(config_path)
-        approvers = cycle.validate_setup(config)
+        static_ids = cycle.validate_setup(config)
     except cycle.ConfigError as exc:
         step = Step("config", False, exc.reason)
         steps.append(step)
@@ -239,10 +239,16 @@ def first_run(
     steps.append(Step("config", True))
     directory = config.state_dir  # the report now lives in the state directory
     report_name = REPORT_FILE
-    if config.owner_account_id in approvers and (
-        config.owner_account_id not in config.approval_excluded_ids
-    ):
-        lines.append("warning: approver_is_launch_account")
+    # the approver lines come from the one owner of them; a role read happens only when the key is on
+    lines.extend(
+        cycle.roster_report(
+            config,
+            static_ids,
+            runner,
+            lambda: cycle.GH_TIMEOUT_S,
+            read=config.approver_roles,
+        )
+    )
 
     # 2. the trigger label (created when missing) and the Approved field (reported only)
     # the config's own trigger label is the one the cycle reads, whatever the default is now
diff --git a/tests/issue_watch/test_first_run.py b/tests/issue_watch/test_first_run.py
index 08609c286..babde330d 100644
--- a/tests/issue_watch/test_first_run.py
+++ b/tests/issue_watch/test_first_run.py
@@ -21,6 +21,7 @@ from superclaude.cli.issue_watch import (
     cycle,
     defaults,
     first_run,
+    github,
     launch,
     record,
     repo_init,
@@ -35,10 +36,12 @@ from .conftest import (
     T_APPROVED,
     FakeClock,
     FakeLauncher,
+    FakeRunner,
     GhWorld,
     default_which,
     launched_outcome,
     result,
+    role_reply,
 )
 
 REPO = "IronbellyOrg/IronClaude"
@@ -340,12 +343,65 @@ def test_the_report_shows_the_open_gate_and_the_launch_account_warning(
     lines = h.report.read_text().splitlines()
     assert launch.GOVERNED_LEVELS_ALLOWED is True
     assert "ship_gate: open (all pipeline levels may launch)" in lines
-    assert "warning: approver_is_launch_account" in lines
+    assert "warning: approver_is_launch_account (static_list)" in lines
     assert "approved_field: approved_field_present" in lines
     assert "trigger_label: created" in lines
     assert out.report == h.report.read_text()
 
 
+def _collaborator_calls(h: Harness) -> list[tuple[str, ...]]:
+    return [a for a in h.router.calls if any("collaborators" in x for x in a)]
+
+
+def test_rule_off_report_adds_only_the_roster_lines_and_makes_no_role_read(
+    tmp_path,
+) -> None:
+    h = Harness(tmp_path)
+    h.run()
+    assert h.report.read_text().splitlines() == [
+        "first-run: passed",
+        "ship_gate: open (all pipeline levels may launch)",
+        "approvers_file static_ids: 2",
+        "approver_roles: off",
+        "trigger_label: created",
+        "approved_field: approved_field_present",
+    ]
+    assert _collaborator_calls(h) == []
+    assert not any("collaborators" in x for a, _ in h.world.runner.calls for x in a)
+
+
+def test_rule_on_report_has_the_roster_gains_loses_and_launch_account_lines(
+    tmp_path,
+) -> None:
+    h = Harness(tmp_path, approvers=(11, LAUNCH_ID), approver_roles="on")
+    script = {}
+    for permission, ids in (("maintain", (33,)), ("admin", ())):
+        argv = tuple(github.argv_role_holders(REPO, permission, 1))
+        rows = [
+            {"login": f"u{i}", "id": i, "type": "User", "role_name": permission}
+            for i in ids
+        ]
+        script[argv] = role_reply(rows, ["Content-Type: application/json"], argv=argv)
+    roles = FakeRunner(script)
+    plain_run = h.router.run
+
+    def run(argv, timeout, *, cwd=None):
+        if tuple(argv) in script:
+            return roles.run(argv, timeout, cwd=cwd)
+        return plain_run(argv, timeout, cwd=cwd)
+
+    h.router.run = run
+    h.run()
+    lines = h.report.read_text().splitlines()
+    assert "approver_roles: on" in lines
+    assert "approver_roles_read: readable (1 holders)" in lines
+    assert "approver_gains_authority_count: 1" in lines
+    assert "approver_gains_authority: 33" in lines
+    assert "approver_loses_authority_count: 0" in lines
+    assert "warning: approver_is_launch_account (static_list)" in lines
+    assert len(roles.calls) == 2  # maintain, then admin
+
+
 def test_the_label_made_is_the_configs_own_trigger_not_the_default(tmp_path) -> None:
     h = Harness(tmp_path, labels={"trigger": "go-watch"})
     h.run()

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: changed behaviour: first_run.py config step now calls cycle.roster_report (Task 11). Dependents outside the touched set: the first-run verb in cli.py calls first_run.run unchanged; docs (Task 15). Note: the first-run report had no count line before, so it gains two lines (count and approver_roles).

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
