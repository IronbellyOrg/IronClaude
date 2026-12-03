8e821246adf58d3faf20244977220845baad5d48
Review one task for spec compliance.

Task brief: ## Task 8: Move `claim-status` onto the snapshot

Depends on: Task 2, Task 5, Task 6, Task 7

Edit `src/superclaude/cli/issue_pipeline/claim_status.py`, `src/superclaude/cli/issue_pipeline/cli.py` and `tests/issue_pipeline/test_claim_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-009, FR-011, FR-024, DD-3, part 3 (FR-024 keys); AC-024.1, AC-024.2.

- `ClaimInputs` (about lines 51-60): replace `approvers` and `excluded_ids` by `policy: ApproverPolicy` (keep `trigger_label`, `approval_label`, `project_id`, `store_created_at`).
- `claim_status(issue, runner, inputs, repo, timeout_for)` (about lines 110-137) keeps its `gh.user` read (about line 119), then builds the snapshot once with `github.approver_snapshot(inputs.policy, runner, roles_timeout, now=...)` (add the optional keywords `roles_timeout_for: Callable[[], float | None] | None = None`, defaulting to `github.bounded_timeout_for(timeout_for, now, github.ROLE_READ_TOTAL_S)`, and `now`) and calls `predicates.approval_of(..., snapshot=snapshot)`, replacing the static snapshot Task 6 put there. `ClaimStatus` (about lines 63-93) gains optional fields for the approver source, detail, role state, read time, read kind and launch-account knowledge; `lines()` keeps the existing seven lines in their order and appends `approver_source`, `approver_detail`, then the FR-024 lines `approver_role_state`, `approver_evidence_read_at`, `role_read_kind` (only when the state is `unreadable` or `rate_limited`), `launch_account` (`known` or `unknown`) and `approver_evidence: verb_snapshot`.
- `cli.py`: `_load_claim_inputs` (about lines 744-765) builds the same policy as Task 7 (static ids read with `allow_empty=config.approver_roles`, `launch_ids` from `owner_account_id`).

Acceptance criteria (AC ids added by the orchestrator, in source order):
T8.AC1: `claim-status` and `approval_of` give the same approval word for the same actor and snapshot (a role-only maintainer is accepted with the rule on and readable roster, refused with the rule off, refused with an unreadable roster).
T8.AC2: AC-024.1: with a readable roster the output holds `approver_role_state: ok`, an ISO time in `approver_evidence_read_at` and `approver_evidence: verb_snapshot`. AC-024.2: with the list call failing as a plain 403 it holds `approver_role_state: unreadable`, `role_read_kind: cannot_list` and the exit code is unchanged.
T8.AC3: An excluded id is refused whatever its role; `ClaimInputs` has no `approvers` or `excluded_ids`.
T8.AC4: The first seven lines of `ClaimStatus.lines()` and their order are unchanged for existing scenarios in `tests/issue_pipeline/test_claim_status.py`; new tests cover the appended lines. With `owner_account_id` unset the output holds `launch_account: unknown`.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 8e821246adf58d3faf20244977220845baad5d48
Diff against the start snapshot: (reviewed tree a1ba137a0bfe84718eabccd1111db0690f0b9fe3; touched files: src/superclaude/cli/issue_pipeline/claim_status.py, src/superclaude/cli/issue_pipeline/cli.py, tests/issue_pipeline/test_claim_status.py)
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
index e84afae5e..55213758d 100644
--- a/src/superclaude/cli/issue_pipeline/claim_status.py
+++ b/src/superclaude/cli/issue_pipeline/claim_status.py
@@ -17,7 +17,7 @@ from __future__ import annotations
 import re
 from collections.abc import Callable
 from dataclasses import dataclass
-from datetime import datetime
+from datetime import datetime, timezone
 
 from superclaude.cli.issue_watch import github as gh
 from superclaude.cli.issue_watch import predicates
@@ -54,8 +54,7 @@ class ClaimInputs:
 
     trigger_label: str
     approval_label: str
-    approvers: frozenset[int]
-    excluded_ids: frozenset[int]
+    policy: predicates.ApproverPolicy
     project_id: str
     store_created_at: datetime
 
@@ -69,6 +68,12 @@ class ClaimStatus:
     edited_since_approval: str
     status: str
     state: str = "open"
+    approver_source: str | None = None
+    approver_detail: str | None = None
+    approver_role_state: str = "off"
+    approver_read_at: datetime | None = None
+    role_read_kind: str | None = None
+    launch_account_known: bool = False
 
     @property
     def ok(self) -> bool:
@@ -82,7 +87,7 @@ class ClaimStatus:
         )
 
     def lines(self) -> list[str]:
-        return [
+        lines = [
             f"issue: {self.issue}",
             f"approval: {self.approval}",
             f"assignee: {self.assignee}",
@@ -90,7 +95,23 @@ class ClaimStatus:
             f"edited_since_approval: {self.edited_since_approval}",
             f"state: {self.state}",
             f"status: {self.status}",
+            f"approver_source: {self.approver_source or 'none'}",
+            f"approver_detail: {self.approver_detail or 'none'}",
+            f"approver_role_state: {self.approver_role_state}",
+            "approver_evidence_read_at: "
+            + (
+                predicates.format_utc(self.approver_read_at)
+                if self.approver_read_at is not None
+                else "none"
+            ),
         ]
+        if self.approver_role_state in ("unreadable", "rate_limited"):
+            lines.append(f"role_read_kind: {self.role_read_kind or 'failed'}")
+        lines.append(
+            f"launch_account: {'known' if self.launch_account_known else 'unknown'}"
+        )
+        lines.append("approver_evidence: verb_snapshot")
+        return lines
 
 
 def _value(read: gh.Read) -> object:
@@ -113,8 +134,11 @@ def claim_status(
     inputs: ClaimInputs,
     repo: str,
     timeout_for: Callable[[], float | None],
+    roles_timeout_for: Callable[[], float | None] | None = None,
+    now: Callable[[], datetime] | None = None,
 ) -> ClaimStatus:
     """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
+    clock = now or (lambda: datetime.now(timezone.utc))
     budget = gh.CallBudget()
     login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
     snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
@@ -126,14 +150,18 @@ def claim_status(
     )
     events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
     labels_now = predicates.with_approval_field(snap.labels, events)
+    roles_timeout = roles_timeout_for or gh.bounded_timeout_for(
+        timeout_for, clock, gh.ROLE_READ_TOTAL_S
+    )
+    approver_snap = gh.approver_snapshot(
+        inputs.policy, runner, roles_timeout, now=clock()
+    )
     approval = predicates.approval_of(
         events,
         labels_now=labels_now,
         trigger_label=inputs.trigger_label,
         approval_label=inputs.approval_label,
-        snapshot=predicates.ApproverSnapshot.static(
-            inputs.approvers, inputs.excluded_ids
-        ),
+        snapshot=approver_snap,
         store_created_at=inputs.store_created_at,
     )
     owned, _ = predicates.is_intended_owner(snap.assignees, login)
@@ -165,4 +193,10 @@ def claim_status(
         edited_since_approval=edited,
         status=status,
         state="open" if snap.state.lower() == "open" else "closed",
+        approver_source=approval.approver_source,
+        approver_detail=approval.approver_detail,
+        approver_role_state=approver_snap.role_state,
+        approver_read_at=approver_snap.read_at,
+        role_read_kind=approver_snap.role_read_kind,
+        launch_account_known=bool(inputs.policy.launch_ids),
     )
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index b407ab149..e5185eee2 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -774,7 +774,14 @@ def _load_claim_inputs(config_path: Path) -> tuple[claim_status.ClaimInputs, str
     The store time comes from ``dispatch.json`` through ``FileStore.load``, which never writes.
     """
     config = cycle.load_config(config_path)
-    approvers = cycle.validate_approvers(config.approvers_file)
+    approvers = cycle.validate_approvers(
+        config.approvers_file, allow_empty=config.approver_roles
+    )
+    launch_ids = (
+        frozenset({config.owner_account_id})
+        if config.owner_account_id is not None
+        else frozenset()
+    )
     try:
         created_at = record.FileStore(config.state_dir).load().created_at
     except record.StoreError as exc:
@@ -783,8 +790,7 @@ def _load_claim_inputs(config_path: Path) -> tuple[claim_status.ClaimInputs, str
         claim_status.ClaimInputs(
             trigger_label=config.trigger_label,
             approval_label=config.approval_label,
-            approvers=approvers,
-            excluded_ids=config.approval_excluded_ids,
+            policy=cycle.approver_policy(config, approvers, launch_ids=launch_ids),
             project_id=config.project_id,
             store_created_at=created_at,
         ),
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
index e4a63e158..f12cea8eb 100644
--- a/tests/issue_pipeline/test_claim_status.py
+++ b/tests/issue_pipeline/test_claim_status.py
@@ -13,8 +13,9 @@ from click.testing import CliRunner
 from superclaude.cli.issue_pipeline import claim_status
 from superclaude.cli.issue_pipeline import cli as cli_mod
 from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from superclaude.cli.issue_watch import github as gh
 from superclaude.cli.issue_watch import record
-from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
+from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL, ApproverPolicy
 from tests.issue_watch.conftest import (
     APPROVER_ID,
     CYCLE_NOW,
@@ -27,6 +28,8 @@ from tests.issue_watch.conftest import (
     default_events,
     label_event,
     make_config,
+    result,
+    role_reply,
 )
 
 N = 9
@@ -53,14 +56,54 @@ def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
     return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))
 
 
-def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
+def policy_for(
+    cfg,
+    *,
+    static: frozenset[int] | None = None,
+    excluded: frozenset[int] | None = None,
+    launch: frozenset[int] = frozenset(),
+    rule: str = "off",
+) -> ApproverPolicy:
+    return ApproverPolicy(
+        cfg.repo,
+        frozenset({APPROVER_ID}) if static is None else static,
+        cfg.approval_excluded_ids if excluded is None else excluded,
+        launch,
+        role_rule=rule,
+    )
+
+
+def script_roles(world: GhWorld, maintain=(), admin=()) -> None:
+    """Script the two role lists (one page each) on the world's runner."""
+    for permission, rows in (("maintain", maintain), ("admin", admin)):
+        argv = tuple(gh.argv_role_holders(world.config.repo, permission, 1))
+        world.runner.script[argv] = role_reply(
+            list(rows), ["content-type: application/json"], argv=argv
+        )
+
+
+def holder(uid: int) -> dict:
+    return {
+        "id": uid,
+        "type": "User",
+        "role_name": "maintain",
+        "permissions": {"admin": False, "maintain": True},
+    }
+
+
+def run_verb(
+    world: GhWorld,
+    monkeypatch,
+    tmp_path: Path,
+    *args: str,
+    policy: ApproverPolicy | None = None,
+):
     """Run ``claim-status`` over the world's runner with the cycle's own config values."""
     cfg = world.config
     inputs = claim_status.ClaimInputs(
         trigger_label=cfg.trigger_label,
         approval_label=cfg.approval_label,
-        approvers=frozenset({APPROVER_ID}),
-        excluded_ids=cfg.approval_excluded_ids,
+        policy=policy or policy_for(cfg),
         project_id=cfg.project_id,
         store_created_at=record.FileStore(cfg.state_dir).load().created_at,
     )
@@ -80,19 +123,35 @@ def fields(output: str) -> dict[str, str]:
     return dict(line.split(": ", 1) for line in output.splitlines())
 
 
-def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
-    result = run_verb(world, monkeypatch, tmp_path)
+def check(world, monkeypatch, tmp_path, *, code: int, policy=None) -> dict[str, str]:
+    result = run_verb(world, monkeypatch, tmp_path, policy=policy)
     assert result.exit_code == code, result.output
     return fields(result.output)
 
 
+FIRST_SEVEN = [
+    "issue",
+    "approval",
+    "assignee",
+    "labels",
+    "edited_since_approval",
+    "state",
+    "status",
+]
+
+
 # --- accepted ---------------------------------------------------------------------
 
 
 def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
     world = make_world(home).issue(N)
-    out = check(world, monkeypatch, home, code=0)
-    assert out == {
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    out = fields(result.output)
+    assert [line.split(": ")[0] for line in result.output.splitlines()][:7] == (
+        FIRST_SEVEN
+    )
+    assert {k: out[k] for k in FIRST_SEVEN} == {
         "issue": str(N),
         "approval": "accepted",
         "assignee": "own",
@@ -101,6 +160,11 @@ def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
         "state": "open",
         "status": "Research",
     }
+    assert out["approver_source"] == "static"
+    assert out["approver_role_state"] == "off"
+    assert out["launch_account"] == "unknown"
+    assert out["approver_evidence"] == "verb_snapshot"
+    assert "role_read_kind" not in out
 
 
 def test_a_closed_issue_is_refused_although_every_other_gate_holds(
@@ -256,8 +320,10 @@ def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
     before = sorted(p.name for p in home.rglob("*"))
     inputs, repo = cli_mod._load_claim_inputs(path)
     assert sorted(p.name for p in home.rglob("*")) == before
-    assert inputs.approvers == frozenset({APPROVER_ID})
-    assert inputs.excluded_ids == frozenset({5})
+    assert inputs.policy.static_ids == frozenset({APPROVER_ID})
+    assert inputs.policy.excluded_ids == frozenset({5})
+    assert inputs.policy.role_rule == "off" and inputs.policy.launch_ids == frozenset()
+    assert not hasattr(inputs, "approvers") and not hasattr(inputs, "excluded_ids")
     assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
     assert repo == cfg.repo
 
@@ -294,7 +360,11 @@ def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
     result = run_verb(world, monkeypatch, home)
     cfg = world.config
     inputs = claim_status.ClaimInputs(
-        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
+        "t",
+        "a",
+        ApproverPolicy("", frozenset(), frozenset(), frozenset()),
+        "P",
+        FIXED_NOW,
     )
     monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
     calls = len(world.runner.calls)
@@ -320,6 +390,88 @@ def test_claim_status_help_exits_zero() -> None:
     assert "--repo" in result.output and "--config" in result.output
 
 
+# --- approver roles (issue 753, Task 8) ---------------------------------------------------
+
+ROLE_FAIL_403 = result(
+    stderr="gh: Must have push access to view repository collaborators. (HTTP 403)\n",
+    returncode=1,
+)
+
+
+def role_only_world(home, rule: str, **roles):
+    """The approval is by APPROVER_ID, who is on no list but holds maintain."""
+    world = make_world(home).issue(N)
+    script_roles(world, maintain=[holder(APPROVER_ID)])
+    for permission, reply in roles.items():
+        argv = tuple(gh.argv_role_holders(world.config.repo, permission, 1))
+        world.runner.script[argv] = reply
+    policy = policy_for(world.config, static=frozenset({1}), rule=rule)
+    return world, policy
+
+
+def test_a_role_only_maintainer_follows_the_rule_and_the_roster(
+    home, monkeypatch
+) -> None:
+    world, policy = role_only_world(home, "on")
+    on = check(world, monkeypatch, home, code=0, policy=policy)
+    assert on["approval"] == "accepted" and on["approver_source"] == "role"
+    world, policy = role_only_world(home, "off")
+    off = check(world, monkeypatch, home, code=1, policy=policy)
+    assert off["approval"] != "accepted" and off["approver_role_state"] == "off"
+    world, policy = role_only_world(home, "on", maintain=ROLE_FAIL_403)
+    bad = check(world, monkeypatch, home, code=1, policy=policy)
+    assert bad["approval"] != "accepted"
+    assert bad["approver_detail"] == "roles_unreadable"
+
+
+def test_a_readable_roster_is_reported_with_its_read_time(home, monkeypatch) -> None:
+    world, policy = role_only_world(home, "on")
+    out = check(world, monkeypatch, home, code=0, policy=policy)
+    assert out["approver_role_state"] == "ok"
+    assert out["approver_evidence"] == "verb_snapshot"
+    assert re.fullmatch(
+        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", out["approver_evidence_read_at"]
+    )
+    assert "role_read_kind" not in out
+
+
+def test_a_plain_403_on_the_list_is_unreadable_and_the_exit_code_is_unchanged(
+    home, monkeypatch
+) -> None:
+    # a static approver stays accepted (exit 0) although the roster cannot be read
+    world, _ = role_only_world(home, "on", maintain=ROLE_FAIL_403)
+    policy = policy_for(world.config, rule="on")
+    out = check(world, monkeypatch, home, code=0, policy=policy)
+    assert out["approver_role_state"] == "unreadable"
+    assert out["role_read_kind"] == "cannot_list"
+    assert out["approver_evidence_read_at"] == "none"
+    assert out["approver_evidence"] == "verb_snapshot"
+
+
+def test_an_excluded_id_is_refused_whatever_its_role(home, monkeypatch) -> None:
+    world, _ = role_only_world(home, "on")
+    policy = policy_for(
+        world.config,
+        static=frozenset({APPROVER_ID}),
+        excluded=frozenset({APPROVER_ID}),
+        rule="on",
+    )
+    out = check(world, monkeypatch, home, code=1, policy=policy)
+    assert out["approval"] != "accepted"
+    assert out["approver_detail"] == "excluded"
+
+
+def test_the_launch_account_line_is_known_only_with_an_owner_account(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N)
+    policy = policy_for(world.config, launch=frozenset({77}))
+    assert (
+        check(world, monkeypatch, home, code=0, policy=policy)["launch_account"]
+        == "known"
+    )
+
+
 # --- read-only proof ---------------------------------------------------------------------
 
 

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff changes ClaimInputs (policy replaces approvers and excluded_ids), claim_status (new optional roles_timeout_for and now keywords; builds the snapshot after gh.user), ClaimStatus (new defaulted fields, lines() appends keys) and issue_pipeline/cli.py _load_claim_inputs. Dependents not in the diff: the claim-status verb command in issue_pipeline/cli.py calls claim_status and prints lines() (output gains lines only; the first seven lines unchanged), tests/issue_pipeline/test_claim_status.py is in the diff. docs/designs/issue-watcher-status-pipelines.md describes the verb (plan Task 15).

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
