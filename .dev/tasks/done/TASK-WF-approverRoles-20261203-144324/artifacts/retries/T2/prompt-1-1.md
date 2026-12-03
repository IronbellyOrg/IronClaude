7ad90e3634b08d3254f03ef334b500f64b3e2387
Review one task for spec compliance.

Task brief: ## Task 2: Add the `approver_roles` and `approval_launch_account_allowed` config keys, the empty-file validator mode and `approver_policy`

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 4.3, 5 (config), FR-020, FR-022, owner decisions 1, 4 and 6; T-CFG.

- Add `"approver_roles"` and `"approval_launch_account_allowed"` to `_TOP_KEYS` (about lines 59-72).
- Add to the frozen `Config` dataclass (about lines 99-114), with defaults so existing constructors keep working: `approver_roles: bool = False` and `approval_launch_account_allowed: bool = False`. In `load_config` (about lines 262-308) parse `approver_roles` as the string `"off"` or `"on"` only (absent means off) and `approval_launch_account_allowed` as a JSON boolean only; anything else raises the existing `config_invalid` through `_invalid(...)`.
- Change `validate_approvers(path, *, allow_empty: bool = False)` (about lines 323-385): `allow_empty` lifts only the refusal for a file that holds no id (about lines 384-385); the symlink, regular-file, owner, mode, size and line-format refusals stay. A file with only comment and blank lines is valid with `allow_empty`.
- Change `approvers_summary(path, *, allow_empty: bool = False)` (about line 389) to pass the flag through, and `validate_setup(config)` (about line 396) to pass `allow_empty=config.approver_roles`.
- Add `approver_policy(config, static_ids, *, launch_ids) -> predicates.ApproverPolicy` returning a policy with `repo=config.repo`, `excluded_ids=config.approval_excluded_ids`, `role_rule="on"` when `config.approver_roles` else `"off"`, and `launch_by_role=config.approval_launch_account_allowed`. This is the single seam that issue 900 will later change.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T2.AC1: A config with `approver_roles: "yes"`, `"ON"`, `true` or `1` is `config_invalid`; absent gives `Config.approver_roles is False`; `"on"` gives True. `approval_launch_account_allowed: "true"` is `config_invalid`; `true` is accepted.
T2.AC2: A config with an unknown top-level key is still `config_invalid` (the closed key set test keeps passing).
T2.AC3: `validate_approvers` on an empty file raises `approvers_invalid` by default and returns an empty `frozenset` with `allow_empty=True`; a file holding `12x` raises `approvers_invalid` in both modes; a symlinked or group-writable file is refused in both modes.
T2.AC4: `validate_setup` on a config with `approver_roles: "on"` and a comment-only approvers file returns an empty frozenset; with the key absent it raises `approvers_invalid`.
T2.AC5: `approver_policy` returns the fields above for a sample config, covered by a test in `tests/issue_watch/test_cycle.py`. Existing tests of `validate_approvers` (37 callers, mostly in `test_cycle.py`) pass unchanged.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 7ad90e3634b08d3254f03ef334b500f64b3e2387
Diff against the start snapshot: (reviewed tree 6f55000b4100136fa6386a003e0ba32425df6d2d; touched files: src/superclaude/cli/issue_watch/cycle.py, tests/issue_watch/test_cycle.py)
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index a6d55577d..35dbe7a1e 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -67,6 +67,8 @@ _TOP_KEYS = frozenset(
         "approvers_file",
         "state_dir",
         "approval_excluded_ids",
+        "approver_roles",
+        "approval_launch_account_allowed",
         "repo",
     }
 )
@@ -112,6 +114,10 @@ class Config:
     """Account ids whose approval never counts (R33); empty by default."""
     repo: str = github.REPO
     """The ``owner/name`` the watcher serves; the fork when the key is absent."""
+    approver_roles: bool = False
+    """True when ``approver_roles`` is ``"on"``: maintain and admin holders approve."""
+    approval_launch_account_allowed: bool = False
+    """True lets the launch account approve through its role (owner decision 1)."""
 
 
 def _invalid(detail: str) -> ConfigError:
@@ -277,6 +283,13 @@ def load_config(path: str | os.PathLike[str]) -> Config:
     if not github.valid_repo(repo):
         raise _invalid("repo must be owner/name (letters, digits, . _ - only)")
 
+    roles = raw.get("approver_roles", "off")
+    if roles not in ("off", "on") or type(roles) is not str:
+        raise _invalid('approver_roles must be the string "off" or "on"')
+    launch_allowed = raw.get("approval_launch_account_allowed", False)
+    if type(launch_allowed) is not bool:
+        raise _invalid("approval_launch_account_allowed must be true or false")
+
     for key in ("worktree", "approvers_file"):
         if not _is_abs_path(raw.get(key)):
             raise _invalid(f"{key} must be an absolute path (a ~ is not expanded)")
@@ -305,6 +318,8 @@ def load_config(path: str | os.PathLike[str]) -> Config:
         state_dir=state_dir,
         approval_excluded_ids=frozenset(excluded),
         repo=repo,
+        approver_roles=roles == "on",
+        approval_launch_account_allowed=launch_allowed,
     )
 
 
@@ -320,11 +335,14 @@ def _approvers_invalid(detail: str) -> ConfigError:
     return ConfigError("approvers_invalid", detail)
 
 
-def validate_approvers(path: str | os.PathLike[str]) -> frozenset[int]:
+def validate_approvers(
+    path: str | os.PathLike[str], *, allow_empty: bool = False
+) -> frozenset[int]:
     """Return the approver account ids in ``path`` (design 4.2, FR-027).
 
     The file must be a regular file (a symlink is refused), owned by the
-    effective UID, not group- or other-writable, and hold at least one id. Blank
+    effective UID, not group- or other-writable, and hold at least one id unless
+    ``allow_empty`` (set when ``approver_roles`` is on). Blank
     lines and lines starting with ``#`` are ignored; any other line must be a
     decimal id. Any failure is ``ConfigError("approvers_invalid")``.
     """
@@ -381,14 +399,16 @@ def validate_approvers(path: str | os.PathLike[str]) -> frozenset[int]:
                 "the approvers file holds a line that is not an account id"
             )
         ids.add(int(text_line))
-    if not ids:
+    if not ids and not allow_empty:
         raise _approvers_invalid("the approvers file holds no account id")
     return frozenset(ids)
 
 
-def approvers_summary(path: str | os.PathLike[str]) -> tuple[str, int]:
+def approvers_summary(
+    path: str | os.PathLike[str], *, allow_empty: bool = False
+) -> tuple[str, int]:
     """Return the file's mtime as a UTC ``Z`` string and its id count (R10)."""
-    count = len(validate_approvers(path))
+    count = len(validate_approvers(path, allow_empty=allow_empty))
     mtime = datetime.fromtimestamp(os.stat(path).st_mtime, tz=timezone.utc)
     return mtime.strftime(_UTC_TS_FORMAT), count
 
@@ -399,7 +419,24 @@ def validate_setup(config: Config) -> frozenset[int]:
         raise ConfigError(
             "worktree_invalid", "the worktree is not an existing directory"
         )
-    return validate_approvers(config.approvers_file)
+    return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)
+
+
+def approver_policy(
+    config: Config,
+    static_ids: frozenset[int],
+    *,
+    launch_ids: frozenset[int],
+) -> predicates.ApproverPolicy:
+    """Build the approver policy for ``config``: the one seam issue 900 changes."""
+    return predicates.ApproverPolicy(
+        repo=config.repo,
+        static_ids=static_ids,
+        excluded_ids=config.approval_excluded_ids,
+        launch_ids=launch_ids,
+        role_rule="on" if config.approver_roles else "off",
+        launch_by_role=config.approval_launch_account_allowed,
+    )
 
 
 class Clock(Protocol):
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 781a1b637..21fe76d11 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -964,6 +964,105 @@ def test_validate_setup_bad_approvers_with_a_good_worktree__fr027(tmp_path):
     _expect("approvers_invalid", "not an account id", cycle.validate_setup, config)
 
 
+@pytest.mark.parametrize("value", ["yes", "ON", "On", True, 1, None, ["on"]])
+def test_load_config_rejects_a_bad_approver_roles__t_cfg(tmp_path, value):
+    path = _write_config(tmp_path, approver_roles=value)
+    _expect("config_invalid", "approver_roles", cycle.load_config, path)
+
+
+def test_load_config_approver_roles_values__t_cfg(tmp_path):
+    assert cycle.load_config(_write_config(tmp_path)).approver_roles is False
+    off = _write_config(tmp_path, approver_roles="off")
+    assert cycle.load_config(off).approver_roles is False
+    on = _write_config(tmp_path, approver_roles="on")
+    assert cycle.load_config(on).approver_roles is True
+
+
+@pytest.mark.parametrize("value", ["true", 1, 0, None, "on"])
+def test_load_config_rejects_a_bad_launch_account_allowed__t_cfg(tmp_path, value):
+    path = _write_config(tmp_path, approval_launch_account_allowed=value)
+    _expect(
+        "config_invalid", "approval_launch_account_allowed", cycle.load_config, path
+    )
+
+
+def test_load_config_launch_account_allowed_values__t_cfg(tmp_path):
+    absent = cycle.load_config(_write_config(tmp_path))
+    assert absent.approval_launch_account_allowed is False
+    on = _write_config(tmp_path, approval_launch_account_allowed=True)
+    assert cycle.load_config(on).approval_launch_account_allowed is True
+
+
+def test_load_config_unknown_key_is_still_refused_with_the_new_keys__t_cfg(tmp_path):
+    path = _write_config(tmp_path, approver_roles="on", approver_role="on")
+    _expect("config_invalid", "unknown", cycle.load_config, path)
+
+
+def test_validate_approvers_allow_empty__t_cfg(tmp_path):
+    empty = _approvers(tmp_path, "", name="empty")
+    comments = _approvers(tmp_path, "# only\n\n", name="comments")
+    for path in (empty, comments):
+        _expect("approvers_invalid", "no account id", cycle.validate_approvers, path)
+        result = cycle.validate_approvers(path, allow_empty=True)
+        assert result == frozenset()
+        assert type(result) is frozenset
+
+
+def test_validate_approvers_allow_empty_keeps_the_other_refusals__t_cfg(tmp_path):
+    bad = _approvers(tmp_path, "12x\n", name="bad")
+    writable = _approvers(tmp_path, "5\n", mode=0o660, name="writable")
+    target = _approvers(tmp_path, "5\n", name="target")
+    link = tmp_path / "link"
+    link.symlink_to(target)
+    for allow in (False, True):
+        _expect(
+            "approvers_invalid",
+            "not an account id",
+            lambda p, a=allow: cycle.validate_approvers(p, allow_empty=a),
+            bad,
+        )
+        for path in (writable, link):
+            with pytest.raises(cycle.ConfigError) as caught:
+                cycle.validate_approvers(path, allow_empty=allow)
+            assert caught.value.reason == "approvers_invalid"
+
+
+def test_approvers_summary_passes_allow_empty__t_cfg(tmp_path):
+    path = _approvers(tmp_path, "# none\n", name="none")
+    assert cycle.approvers_summary(path, allow_empty=True)[1] == 0
+    _expect("approvers_invalid", "no account id", cycle.approvers_summary, path)
+
+
+def test_validate_setup_empty_file_depends_on_approver_roles__t_cfg(tmp_path):
+    comments = _approvers(tmp_path, "# nobody\n", name="comments")
+    on = make_config(tmp_path, approvers_file=comments, approver_roles=True)
+    assert cycle.validate_setup(on) == frozenset()
+    off = make_config(tmp_path, approvers_file=comments)
+    _expect("approvers_invalid", "no account id", cycle.validate_setup, off)
+
+
+def test_approver_policy_fields__t_cfg(tmp_path):
+    config = make_config(
+        tmp_path,
+        repo="octo/repo",
+        approval_excluded_ids=frozenset({9}),
+        approver_roles=True,
+        approval_launch_account_allowed=True,
+    )
+    policy = cycle.approver_policy(config, frozenset({1, 2}), launch_ids=frozenset({3}))
+    assert policy.repo == "octo/repo"
+    assert policy.static_ids == frozenset({1, 2})
+    assert policy.excluded_ids == frozenset({9})
+    assert policy.launch_ids == frozenset({3})
+    assert policy.role_rule == "on"
+    assert policy.launch_by_role is True
+    plain = cycle.approver_policy(
+        make_config(tmp_path), frozenset(), launch_ids=frozenset()
+    )
+    assert plain.role_rule == "off"
+    assert plain.launch_by_role is False
+
+
 def test_validate_setup_reasons_exit_2__fr027():
     assert cycle.exit_for("worktree_invalid") == 2
     assert cycle.exit_for("approvers_invalid") == 2

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff changes validate_approvers and approvers_summary (new keyword-only allow_empty with default False), validate_setup (now passes allow_empty=config.approver_roles), Config (two new defaulted fields) and load_config. Dependents not in the diff: src/superclaude/cli/issue_watch/generate.py and cli.py and first_run.py (call validate_approvers or validate_setup or approvers_summary with the old arguments, unchanged behaviour with the default), src/superclaude/cli/issue_pipeline/cli.py (calls validate_approvers, unchanged with the default). Plan Tasks 7, 8, 11, 12, 13 later change those callers.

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
