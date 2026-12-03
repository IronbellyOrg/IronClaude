5bf5191e066fb3055e97c908fc34e0519c8801cf
Review one task for spec compliance.

Task brief: ## Task 13: Stop the generator reading maintainers, write `approver_roles: "on"`, and drop the old reason texts

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/generate.py`, `src/superclaude/cli/issue_watch/dispatch.py`, `tests/issue_watch/test_generate.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_dispatch.py`. Source sections: 6 (rows 5 and 6), FR-014, FR-020, FR-022, owner decisions 4 and 6; T-GEN.

- In `ensure_config` (about lines 196-288) remove the maintainer union (about lines 239-242) and the helpers `argv_maintainers` (about lines 117-126) and `_maintainers` (about lines 172-179). Keep the fixed-login id reads and `approvers.discard(account)` (the generated file never holds the launch account). Remove the `no_approvers` skip (about lines 246-247). The approvers file holds the sorted fixed-login ids, or one comment line (`# approvers for the issue watcher`) when none remain. Add `"approver_roles": "on"` to the generated config (about lines 250-259; `enabled` stays false). Validate with `cycle.validate_approvers(approvers_path, allow_empty=True)` (about line 273).
- Keep the exclusive-create writes and the skips when the config or approvers file exists (about lines 211-214): an existing file is never overwritten, rewritten or deleted.
- In `dispatch.py` remove the reason texts for `maintainers_read_failed` and `no_approvers` (about lines 91-92) and make sure no other reference to either remains. The two reasons leave `generate.py` and `dispatch.py` in this same task, so the dispatch reason table test stays consistent.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T13.AC1: Generation makes no `collaborators` call (the `FakeRunner` script has no such argv and `unexpected` stays empty) and produces a config holding `approver_roles: "on"` and `enabled: false` that `cycle.load_config` accepts.
T13.AC2: Generation with fixed logins equal to only the launch account produces a comment-only approvers file and a valid config; `cycle.validate_setup` accepts it.
T13.AC3: Running generation when the approvers file already exists leaves the file's bytes, mode and mtime unchanged and returns the reason `approvers_file_exists`.
T13.AC4: `grep -rn "maintainers_read_failed\|no_approvers\|argv_maintainers" src tests` finds no remaining reference; the tests that listed the generator argv builders (`tests/issue_watch/test_security_invariants.py` near lines 1136-1164) and the dispatch reason table are updated.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 5bf5191e066fb3055e97c908fc34e0519c8801cf
Diff against the start snapshot: (reviewed tree fef55fb2915047812dca751393e31e51d2e6f0e3; touched files: src/superclaude/cli/issue_watch/dispatch.py, src/superclaude/cli/issue_watch/generate.py, tests/issue_watch/test_generate.py, tests/issue_watch/test_security_invariants.py)
diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index f251b83ee..704ddbf6a 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -88,8 +88,6 @@ SKIP_REASONS: dict[str, str] = {
     "approvers_file_exists": "an approvers file is there without a config; never overwritten (generation)",
     "account_read_failed": "gh api user could not be read (config generation)",
     "approver_read_failed": "a fixed approver login could not be turned into an id (generation)",
-    "maintainers_read_failed": "the repo's maintainers could not be read (config generation)",
-    "no_approvers": "no approver is left once the launch account is removed (config generation)",
     "generated_invalid": "the generated config failed its own validation and was removed (generation)",
     "path_in_tmp": "the Orca repo path is under /tmp (from the repo list)",
     "origin_unreadable": "git could not read the repo's origin (from the repo list)",
diff --git a/src/superclaude/cli/issue_watch/generate.py b/src/superclaude/cli/issue_watch/generate.py
index 72accaab7..5563292e7 100644
--- a/src/superclaude/cli/issue_watch/generate.py
+++ b/src/superclaude/cli/issue_watch/generate.py
@@ -8,10 +8,10 @@ from GitHub (every call is a read), then writes the approvers file and the confi
    ``no_project``; several use the id of the defaults map when it names one of them, else give
    ``project_ambiguous``;
 3. the approvers (R4): the fixed logins of the defaults, turned into account ids with
-   ``gh api users/<login>``, plus the repository's maintainers from
-   ``gh api repos/<owner>/<name>/collaborators?permission=maintain``. The launch account's own
+   ``gh api users/<login>``. Repository roles are read by the loop itself (``approver_roles``
+   is written as ``"on"``), so no collaborators call is made here. The launch account's own
    id is never written to a generated approvers file (the warn-only exclusion of Task 9 stays the
-   owner's choice for a hand-written one).
+   owner's choice for a hand-written one); with no id left the file holds one comment line.
 
 The result is checked with ``cycle.load_config`` and ``cycle.validate_approvers`` before it is
 kept. A file that exists is never overwritten, and a generated config starts ``enabled: false``.
@@ -114,18 +114,6 @@ def argv_projects(repo: str) -> list[str]:
     ]
 
 
-def argv_maintainers(repo: str) -> list[str]:
-    return [
-        "gh",
-        "api",
-        "--method",
-        "GET",
-        f"repos/{_repo_arg(repo)}/collaborators?permission=maintain&per_page=100",
-        "--jq",
-        "[.[] | {id}]",
-    ]
-
-
 # --- reading -----------------------------------------------------------------------------
 
 
@@ -169,16 +157,6 @@ def _projects(runner: Runner, repo: str) -> list[str] | None:
     return ids
 
 
-def _maintainers(runner: Runner, repo: str) -> set[int] | None:
-    data = _json(runner.run(argv_maintainers(repo), TIMEOUT_S))
-    if not isinstance(data, list):
-        return None
-    ids = {_account_id(row.get("id")) for row in data if isinstance(row, dict)}
-    if len(ids) != len(data) or None in ids:
-        return None
-    return {i for i in ids if i is not None}
-
-
 # --- writing -----------------------------------------------------------------------------
 
 
@@ -236,20 +214,15 @@ def ensure_config(
         if found is None:
             return _skip(name, "approver_read_failed")
         approvers.add(found)
-    maintainers = _maintainers(runner, repo)
-    if maintainers is None:
-        return _skip(name, "maintainers_read_failed")
-    approvers |= maintainers
     approvers.discard(
         account
     )  # the launch account never approves from a generated file
-    if not approvers:
-        return _skip(name, "no_approvers")
 
     state_dir = base.state_dir.expanduser() / "issue-watch" / name
     raw = {
         "schema_version": cycle.SCHEMA_VERSION,
         "enabled": False,
+        "approver_roles": "on",
         "repo": repo,
         "project_id": project_id,
         "owner_account_id": account,
@@ -265,12 +238,16 @@ def ensure_config(
     staged = directory / f".{name}.json.new"
     wrote_approvers = False
     try:
-        _write_new(approvers_path, "".join(f"{i}\n" for i in sorted(approvers)))
+        _write_new(
+            approvers_path,
+            "".join(f"{i}\n" for i in sorted(approvers))
+            or "# approvers for the issue watcher\n",
+        )
         wrote_approvers = True
         staged.unlink(missing_ok=True)
         _write_new(staged, json.dumps(raw, indent=2, sort_keys=True) + "\n")
         cycle.load_config(staged)
-        cycle.validate_approvers(approvers_path)
+        cycle.validate_approvers(approvers_path, allow_empty=True)
         os.link(
             staged, config_path
         )  # fails if the config appeared meanwhile: no overwrite
diff --git a/tests/issue_watch/test_generate.py b/tests/issue_watch/test_generate.py
index d96cc137d..ab37e6f36 100644
--- a/tests/issue_watch/test_generate.py
+++ b/tests/issue_watch/test_generate.py
@@ -7,6 +7,7 @@ would show as a file under ``tmp_path / "home"`` and the tests assert there is n
 from __future__ import annotations
 
 import json
+import os
 import stat
 from pathlib import Path
 
@@ -35,7 +36,6 @@ def _world(
     *,
     account=LAUNCH_ID,
     projects=("PVT_one",),
-    maintainers=(33,),
     fixed=None,
 ):
     """A scripted gh for one repo, keyed by the exact argv the module builds."""
@@ -45,9 +45,6 @@ def _world(
         if account is not None
         else result(stderr="HTTP 401", returncode=1),
         tuple(generate.argv_projects(slug)): result(stdout=_projects_reply(*projects)),
-        tuple(generate.argv_maintainers(slug)): result(
-            stdout=json.dumps([{"id": m} for m in maintainers])
-        ),
     }
     for login, ident in fixed.items():
         script[tuple(generate.argv_user_id(login))] = result(
@@ -103,7 +100,8 @@ def test_a_repo_with_one_project_gets_a_valid_disabled_config(tmp_path, base) ->
     )
     loaded = cycle.load_config(config)  # the generated config passes the real loader
     assert loaded.enabled is False and loaded.repo == "IronbellyOrg/IronClaude"
-    assert cycle.validate_approvers(loaded.approvers_file) == {11, 22, 33}
+    assert raw["approver_roles"] == "on"
+    assert cycle.validate_approvers(loaded.approvers_file) == {11, 22}
     _no_write_under_home(tmp_path)
 
 
@@ -163,45 +161,49 @@ def test_a_non_numeric_account_id_is_a_failed_read(tmp_path, base) -> None:
     assert (out.status, out.reason) == ("skipped", "account_read_failed")
 
 
-def test_maintainers_are_added_to_the_fixed_approvers(tmp_path, base) -> None:
-    runner = Runner(_world(maintainers=(33, 44, 55)))
+def test_generation_makes_no_collaborators_call_and_turns_roles_on(
+    tmp_path, base
+) -> None:
+    runner = Runner(_world())  # an unscripted argv would fail the Runner's assert
     out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    assert cycle.validate_approvers(out.approvers_path) == {11, 22, 33, 44, 55}
-    assert out.approvers_path.read_text() == "11\n22\n33\n44\n55\n"
+    assert out.status == "generated"
+    assert not any("collaborators" in " ".join(c) for c in runner.calls)
+    raw = json.loads(out.config_path.read_text())
+    assert raw["approver_roles"] == "on" and raw["enabled"] is False
+    assert cycle.load_config(out.config_path).enabled is False
+    assert out.approvers_path.read_text() == "11\n22\n"
 
 
 def test_the_launch_account_id_is_never_written_to_the_approvers_file(
     tmp_path, base
 ) -> None:
-    # a maintainer and a fixed login both resolve to the launch account
-    runner = Runner(
-        _world(
-            maintainers=(33, LAUNCH_ID), fixed={"ironbelly": LAUNCH_ID, "clayphi": 22}
-        )
-    )
+    runner = Runner(_world(fixed={"ironbelly": LAUNCH_ID, "clayphi": 22}))
     out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
     assert out.status == "generated"
     ids = cycle.validate_approvers(out.approvers_path)
-    assert LAUNCH_ID not in ids and ids == {22, 33}
+    assert LAUNCH_ID not in ids and ids == {22}
 
 
-def test_a_launch_account_that_is_the_only_approver_leaves_no_approvers(
+def test_a_launch_account_that_is_the_only_approver_leaves_a_comment_only_file(
     tmp_path, base
 ) -> None:
-    runner = Runner(_world(maintainers=(LAUNCH_ID,), fixed={"ironbelly": LAUNCH_ID}))
+    runner = Runner(_world(fixed={"ironbelly": LAUNCH_ID}))
     out = generate.ensure_config(
         _record(), defaults.Defaults(approver_logins=("ironbelly",)), runner, base
     )
-    assert (out.status, out.reason) == ("skipped", "no_approvers")
-    assert not base.config_dir.exists()
+    assert out.status == "generated" and out.reason is None
+    assert out.approvers_path.read_text() == "# approvers for the issue watcher\n"
+    assert cycle.validate_approvers(out.approvers_path, allow_empty=True) == set()
+    config = cycle.load_config(out.config_path)
+    config.worktree.mkdir(parents=True)  # validate_setup wants the worktree to exist
+    cycle.validate_setup(config)
 
 
-@pytest.mark.parametrize("failing", ["approver", "maintainers", "projects"])
+@pytest.mark.parametrize("failing", ["approver", "projects"])
 def test_a_failed_read_is_a_skip_and_writes_nothing(tmp_path, base, failing) -> None:
     script = _world()
     key = {
         "approver": tuple(generate.argv_user_id("clayphi")),
-        "maintainers": tuple(generate.argv_maintainers("IronbellyOrg/IronClaude")),
         "projects": tuple(generate.argv_projects("IronbellyOrg/IronClaude")),
     }[failing]
     script[key] = result(stderr="HTTP 502", returncode=1)
@@ -211,7 +213,6 @@ def test_a_failed_read_is_a_skip_and_writes_nothing(tmp_path, base, failing) ->
         out.reason
         == {
             "approver": "approver_read_failed",
-            "maintainers": "maintainers_read_failed",
             "projects": "project_read_failed",
         }[failing]
     )
@@ -242,10 +243,16 @@ def test_a_second_call_after_generation_changes_nothing(tmp_path, base) -> None:
 def test_a_leftover_approvers_file_is_never_overwritten(tmp_path, base) -> None:
     directory = base.config_dir / "issue-watch.d"
     directory.mkdir(parents=True)
-    (directory / "IronClaude-approvers.txt").write_text("999\n")
+    approvers = directory / "IronClaude-approvers.txt"
+    approvers.write_text("999\n")
+    approvers.chmod(0o640)
+    os.utime(approvers, (1_000_000_000, 1_000_000_000))
+    before = approvers.stat()
     out = generate.ensure_config(_record(), defaults.Defaults(), Runner(_world()), base)
     assert (out.status, out.reason) == ("skipped", "approvers_file_exists")
-    assert (directory / "IronClaude-approvers.txt").read_text() == "999\n"
+    after = approvers.stat()
+    assert approvers.read_bytes() == b"999\n"
+    assert (after.st_mode, after.st_mtime_ns) == (before.st_mode, before.st_mtime_ns)
     assert not (directory / "IronClaude.json").exists()
 
 
@@ -291,8 +298,8 @@ def test_every_call_is_a_read_and_each_rest_call_carries_method_get(
 ) -> None:
     runner = Runner(_world())
     generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    # the account, the Projects, the two fixed logins and the maintainers
-    assert len(runner.calls) == 5
+    # the account, the Projects and the two fixed logins
+    assert len(runner.calls) == 4
     for argv in runner.calls:
         text = " ".join(argv)
         assert argv[:2] == ("gh", "api")
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index 0ac31e256..f89dd5cd4 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -1182,7 +1182,6 @@ def test_the_argv_builders_of_the_generator_are_reads_with_no_text_field():
         generate.argv_account(),
         generate.argv_user_id("ironbelly"),
         generate.argv_projects("IronbellyOrg/IronClaude"),
-        generate.argv_maintainers("IronbellyOrg/IronClaude"),
     ]
     for argv in argvs:
         assert argv[:2] == ["gh", "api"], argv
@@ -1198,8 +1197,6 @@ def test_the_argv_builders_of_the_generator_are_reads_with_no_text_field():
     for bad in ("a/b/c", "", "a b/c", "-a/b"):
         with pytest.raises(ValueError):
             generate.argv_projects(bad)
-        with pytest.raises(ValueError):
-            generate.argv_maintainers(bad)
     for bad in ("-x", "a b", "", "a/b", "x" * 40):
         with pytest.raises(ValueError):
             generate.argv_user_id(bad)

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: removed symbols: generate.argv_maintainers, generate._maintainers, reasons maintainers_read_failed and no_approvers (dispatch.py reason texts). Repo-wide grep over src and tests finds no remaining reference (run by the orchestrator). Dependents outside the touched set: the generate verb in cli.py calls ensure_config unchanged; docs (Task 15).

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
