649240b0e9c0851e2c7532a808f1f4786465a0b9
Review one task for spec compliance.

Task brief: ## Task 1: Add the approver membership types and `verdict` to predicates.py

Edit `src/superclaude/cli/issue_watch/predicates.py` (pure module, standard library imports only) next to `ApprovalResult` (about line 182), and add tests to `tests/issue_watch/test_predicates.py`. Source sections: 4.1, 5, owner decisions 1 and 4; AC-003.2, AC-004.1, T-VERDICT.

Add frozen dataclasses and constants:
- `ApproverPolicy(repo: str, static_ids: frozenset[int], excluded_ids: frozenset[int], launch_ids: frozenset[int], role_rule: str = "off", launch_by_role: bool = False)`.
- `ApproverSnapshot(policy: ApproverPolicy, host: str = "github.com", role_ids: frozenset[int] | None = None, role_state: str = "off", role_read_kind: str | None = None, wait_s: int | None = None, read_at: datetime | None = None)` with a static method `static(ids, excluded=frozenset(), launch=frozenset())` that returns a roles-off snapshot (`repo` empty string). This is the one constructor every roles-off test and path uses.
- `Verdict(allowed: bool, reason: str, source: str)`.
- Closed sets `VERDICT_REASONS`, `VERDICT_SOURCES`, `ROLE_STATES`, `ROLE_READ_KINDS`, `ROLE_RULES` holding the words in the Constraints.
- `verdict(snapshot, actor_id: object) -> Verdict`. First match wins. First: an actor id that is not `type(x) is int` with `x > 0` (a `bool` is not an int here, as in the existing test at `predicates.py:278`) gives `invalid_actor`, source `none`. Second: an id in `policy.excluded_ids` gives `excluded`. Third: an id in `policy.static_ids` gives `allowed`, source `static`. Fourth, unless `policy.launch_by_role` is true: an id in `policy.launch_ids` gives `launch_account`. Fifth, only when `policy.role_rule == "on"`: `role_state` other than `ok` gives `roles_unreadable`. Sixth, only when the rule is `on`: an id in `role_ids` gives `allowed`, source `role`. Last: `not_member`. Excluded wins under both rule values.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T1.AC1: A table test in `tests/issue_watch/test_predicates.py` covers every rule and these combinations: excluded and static gives `excluded`; excluded and role gives `excluded`; launch account and static gives `allowed` with source `static`; launch account and role gives `launch_account`; launch account with `launch_by_role` true and a role gives `allowed`; role rule `off` and a role-only actor gives `not_member`; role state `unreadable` and `rate_limited` give `roles_unreadable` for a non-static actor and `allowed` for a static one.
T1.AC2: `True`, `False`, `0`, `-5`, `None`, `"7"` and `7.0` as actor id give `invalid_actor` in every snapshot.
T1.AC3: `ApproverSnapshot.static({1})` has `role_state == "off"`, `role_ids is None` and `policy.role_rule == "off"`.
T1.AC4: `uv run pytest tests/issue_watch/test_module_boundaries.py -q` passes with no edit to that file.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 649240b0e9c0851e2c7532a808f1f4786465a0b9
Diff against the start snapshot: (reviewed tree c5012717e8d9523558c40b2e4667660184bbdfa6; touched files: src/superclaude/cli/issue_watch/predicates.py, tests/issue_watch/test_predicates.py)
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 28b89d8fb..f41b5f5c8 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -189,6 +189,97 @@ class ApprovalResult:
     approved_at: datetime | None
 
 
+VERDICT_REASONS = frozenset(
+    {
+        "allowed",
+        "invalid_actor",
+        "excluded",
+        "launch_account",
+        "roles_unreadable",
+        "not_member",
+    }
+)
+VERDICT_SOURCES = frozenset({"role", "static", "none"})
+ROLE_STATES = frozenset({"off", "ok", "unreadable", "rate_limited"})
+ROLE_READ_KINDS = frozenset(
+    {
+        "rate_limited",
+        "incomplete",
+        "non_json",
+        "gh_timeout",
+        "budget_exhausted",
+        "auth_failed",
+        "failed",
+        "cannot_list",
+    }
+)
+ROLE_RULES = frozenset({"off", "on"})
+
+
+@dataclass(frozen=True)
+class ApproverPolicy:
+    """Who may approve for one repository, before any role read."""
+
+    repo: str
+    static_ids: frozenset[int]
+    excluded_ids: frozenset[int]
+    launch_ids: frozenset[int]
+    role_rule: str = "off"
+    launch_by_role: bool = False
+
+
+@dataclass(frozen=True)
+class ApproverSnapshot:
+    """A policy plus the role holders read once for a cycle or verb run."""
+
+    policy: ApproverPolicy
+    host: str = "github.com"
+    role_ids: frozenset[int] | None = None
+    role_state: str = "off"
+    role_read_kind: str | None = None
+    wait_s: int | None = None
+    read_at: datetime | None = None
+
+    @staticmethod
+    def static(
+        ids: Iterable[int],
+        excluded: Iterable[int] = frozenset(),
+        launch: Iterable[int] = frozenset(),
+    ) -> ApproverSnapshot:
+        """Return a roles-off snapshot (empty repo) over fixed id sets."""
+        return ApproverSnapshot(
+            ApproverPolicy("", frozenset(ids), frozenset(excluded), frozenset(launch))
+        )
+
+
+@dataclass(frozen=True)
+class Verdict:
+    """Answer of ``verdict``: allowed or not, why, and which source allowed it."""
+
+    allowed: bool
+    reason: str
+    source: str
+
+
+def verdict(snapshot: ApproverSnapshot, actor_id: object) -> Verdict:
+    """Decide whether ``actor_id`` may approve; the one membership function."""
+    if type(actor_id) is not int or actor_id <= 0:
+        return Verdict(False, "invalid_actor", "none")
+    policy = snapshot.policy
+    if actor_id in policy.excluded_ids:
+        return Verdict(False, "excluded", "none")
+    if actor_id in policy.static_ids:
+        return Verdict(True, "allowed", "static")
+    if not policy.launch_by_role and actor_id in policy.launch_ids:
+        return Verdict(False, "launch_account", "none")
+    if policy.role_rule == "on":
+        if snapshot.role_state != "ok":
+            return Verdict(False, "roles_unreadable", "none")
+        if actor_id in (snapshot.role_ids or frozenset()):
+            return Verdict(True, "allowed", "role")
+    return Verdict(False, "not_member", "none")
+
+
 def is_intended_owner(
     assignees: Iterable[str], own_login: str
 ) -> tuple[bool, str | None]:
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index 9c9774aca..afb12cb32 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -15,6 +15,8 @@ from superclaude.cli.issue_watch.audit import REASONS
 from superclaude.cli.issue_watch.predicates import (
     ADVANCE_MARKER_PREFIX,
     IMPLEMENT_SOURCE_STATUSES,
+    ApproverPolicy,
+    ApproverSnapshot,
     CommentEdit,
     DiscoveredIssue,
     EditEvidence,
@@ -22,6 +24,7 @@ from superclaude.cli.issue_watch.predicates import (
     MarkerEvidence,
     ProjectItem,
     StatusEvent,
+    Verdict,
     advance_marker_newer,
     approval_of,
     eligibility_order,
@@ -36,6 +39,7 @@ from superclaude.cli.issue_watch.predicates import (
     unchanged_since,
     valid_issue_number,
     valid_operation_id,
+    verdict,
 )
 
 T0 = datetime(2026, 11, 1, 12, 0, 0, tzinfo=timezone.utc)
@@ -988,3 +992,93 @@ def test_every_predicate_reason_is_in_the_audit_table() -> None:
         is_intended_owner({"other"}, OWN_LOGIN)[1],
     }
     assert observed == returned
+
+
+def _snap(
+    *,
+    static=(),
+    excluded=(),
+    launch=(),
+    rule="off",
+    launch_by_role=False,
+    state="off",
+    roles=None,
+):
+    policy = ApproverPolicy(
+        "o/r",
+        frozenset(static),
+        frozenset(excluded),
+        frozenset(launch),
+        rule,
+        launch_by_role,
+    )
+    return ApproverSnapshot(
+        policy,
+        role_ids=None if roles is None else frozenset(roles),
+        role_state=state,
+    )
+
+
+VERDICT_TABLE = [
+    # (snapshot kwargs, actor, allowed, reason, source)
+    (dict(static={5}, excluded={5}), 5, False, "excluded", "none"),
+    (
+        dict(excluded={5}, rule="on", state="ok", roles={5}),
+        5,
+        False,
+        "excluded",
+        "none",
+    ),
+    (dict(static={1}, launch={1}), 1, True, "allowed", "static"),
+    (
+        dict(launch={1}, rule="on", state="ok", roles={1}),
+        1,
+        False,
+        "launch_account",
+        "none",
+    ),
+    (
+        dict(launch={1}, launch_by_role=True, rule="on", state="ok", roles={1}),
+        1,
+        True,
+        "allowed",
+        "role",
+    ),
+    (dict(roles={7}, state="ok"), 7, False, "not_member", "none"),
+    (dict(rule="on", state="unreadable"), 7, False, "roles_unreadable", "none"),
+    (dict(rule="on", state="rate_limited"), 7, False, "roles_unreadable", "none"),
+    (dict(static={7}, rule="on", state="unreadable"), 7, True, "allowed", "static"),
+    (dict(static={7}, rule="on", state="rate_limited"), 7, True, "allowed", "static"),
+    (dict(rule="on", state="ok", roles={7}), 7, True, "allowed", "role"),
+    (dict(rule="on", state="ok", roles={8}), 7, False, "not_member", "none"),
+]
+
+
+@pytest.mark.parametrize(
+    ("kwargs", "actor", "allowed", "reason", "source"), VERDICT_TABLE
+)
+def test_verdict_table__t_verdict(kwargs, actor, allowed, reason, source) -> None:
+    assert verdict(_snap(**kwargs), actor) == Verdict(allowed, reason, source)
+
+
+@pytest.mark.parametrize("bad", [True, False, 0, -5, None, "7", 7.0])
+@pytest.mark.parametrize(
+    "kwargs",
+    [
+        {},
+        dict(static={1, 7}),
+        dict(rule="on", state="ok", roles={1, 7}),
+        dict(rule="on", state="unreadable"),
+    ],
+)
+def test_verdict_invalid_actor_id__t_verdict(bad, kwargs) -> None:
+    assert verdict(_snap(**kwargs), bad) == Verdict(False, "invalid_actor", "none")
+
+
+def test_static_snapshot_is_roles_off__t_verdict() -> None:
+    snap = ApproverSnapshot.static({1})
+    assert snap.role_state == "off"
+    assert snap.role_ids is None
+    assert snap.policy.role_rule == "off"
+    assert snap.policy.repo == ""
+    assert verdict(snap, 1).source == "static"

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff adds new symbols only (ApproverPolicy, ApproverSnapshot, Verdict, the closed sets, verdict) to predicates.py; no existing symbol's definition, signature or behaviour changed, so no existing dependent is affected.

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
