ee5ac6fec8234f67b65c6935e1b7b998e09b21c3
Review one task for spec compliance.

Task brief: ## Task 5: Add `repo_role_holders`, the closed kind table, `approver_snapshot` and the bounded timeout helper

Depends on: Task 1, Task 4

Edit `src/superclaude/cli/issue_watch/github.py` and `tests/issue_watch/conftest.py`; add fixtures under `tests/issue_watch/fixtures/_assumed_shape/` (JSON, loaded through the fixture loader near lines 342-369 of `conftest.py`, where `FIXTURE_DIR` is `_assumed_shape`); add tests to `tests/issue_watch/test_github.py`. Source sections: 4.2, 3.3, FR-001, FR-002, FR-018, NFR-001, DD-2, DD-7, part 3 (F-01, F-02, R2-04); T-ROLE, T-FAIL, T-COST.

- `repo_role_holders(runner, timeout_for, *, repo: str) -> Read` runs two paged reads through `_rest_read` (permission `maintain`, then `admin`) with `budget=None` (shared calls; never `CallBudget.spend`), `include_headers=True` and an `on_fail` mapper, and returns the union of qualifying ids as a `frozenset[int]`. A row qualifies only when its `id` is a positive non-Boolean int, `type` is `User` and `role_name` is exactly `maintain` or `admin`. A row with no `role_name`, a non-string or empty `role_name`, a Boolean or null `id`, or a present `permissions.admin` or `permissions.maintain` that disagrees with `role_name` (present and false for the matching role) makes the whole read unreadable (raise the module's `_Malformed` from the row parser so `_rest_read` returns kind `non_json`). An absent optional boolean is no information. A repeated id inside one read is unreadable (`incomplete`, existing behaviour). A row present in both reads is one id in the union. A read that fails stops at once, so a failed read makes at most `PAGE_CAP` calls and a complete one at most `2 x PAGE_CAP`.
- The `on_fail` mapper reads the HTTP status of a failed reply from its stderr (use the existing sign tables beside `GH_ERROR_SIGNS`, about lines 406-410; locate by name): a plain HTTP 403 without rate-limit text, or HTTP 404, gives `Read(None, "cannot_list", "cannot_list", ...)`; every other failed reply is `_failed(reply, ...)` with the reply kind. A redirect and a 304 without a body are not `ok` JSON, so they fall to `non_json` or `failed`.
- One table `_ROLE_KINDS` beside `_SHARED_REASONS` (about line 626) maps every kind the read can return onto the closed role read kinds: `timeout` and `transient` to `gh_timeout`; `scope_missing` and `failed` to `failed`; `auth_failed`, `rate_limited`, `non_json`, `incomplete`, `budget_exhausted` and `cannot_list` to themselves. `repo_role_holders` applies it to the finished `Read`, so `_NO_CALL` (kind `budget_exhausted`, returned when `timeout_for()` gives None) and the `incomplete` and `non_json` results that never pass through `on_fail` are mapped too; an unknown kind maps to `failed`. A role read never returns a kind outside `predicates.ROLE_READ_KINDS`.
- `approver_snapshot(policy, runner, timeout_for, *, now) -> ApproverSnapshot`: with `policy.role_rule == "off"` it makes no call and returns role state `off`; with `"on"` it calls `repo_role_holders`; success gives `role_ids` and state `ok` with `read_at=now`; `rate_limited` gives state `rate_limited` and `wait_s` taken from the failed read's `retry_after_s` when it is 1 to 3600 and otherwise 3600 (`RATE_LIMIT_MAX_WAIT_S`); every other failure gives state `unreadable` with the mapped `role_read_kind` (including `cannot_list`).
- `bounded_timeout_for(timeout_for, now: Callable[[], datetime], total_s: float) -> Callable[[], float | None]` returns a timeout function that takes its start time from the first call and, on each call, returns None once `total_s` has elapsed and otherwise the smaller of `timeout_for()` and the time left. `ROLE_READ_TOTAL_S = 60` is its one value for roles. Verbs and the watcher both use it, so the role read has a total time budget everywhere.
- Add the shared fixture `role_reply(...)` to `tests/issue_watch/conftest.py`: it builds a scripted list reply (rows plus an optional header block) for `FakeRunner`.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T5.AC1: The new fixtures follow the observed row shape (keys `id`, `type`, `role_name`, `permissions` with `admin`, `maintain`, `pull`, `push`, `triage`) and include one fixture where the maintain read also returns the admin row, as observed on 2026-12-03; the union is still exactly one id per person. Plain 403 and 404 stderr fixtures are added next to the existing `gh_stderr_*` fixtures in `fixtures/_assumed_shape/`.
T5.AC2: With the maintain read returning ids 11 and 12 and the admin read returning 12 and 13, all with matching `role_name`, the snapshot's role set is {11, 12, 13} and state is `ok`.
T5.AC3: A `maintain`-filter row whose `role_name` is `write`, `triage` or a custom name is not a holder; a row of type `Bot` or `Organization` is not a holder; a `maintain` row with no `permissions.maintain` key is a holder; a `maintain` row with `permissions.maintain` false makes the snapshot unreadable; a row without `role_name` makes it unreadable.
T5.AC4: Page one full and page two failing with a transient error: state `unreadable`, kind `gh_timeout`, and no id from page one is in `role_ids`. Five full pages: unreadable with kind `incomplete`. Stderr HTTP 401: `auth_failed`. Plain HTTP 403 and HTTP 404: `cannot_list`. A rate-limited 403 in the `--include` layout with `Retry-After: 120`: state `rate_limited`, `wait_s` 120; the same reply without a header block gives `wait_s` 3600. A rate-limited reply with HTTP 429 and `Retry-After` gives the same. A timed-out call, a non-JSON body, a repeated id and a redirect each give `unreadable` with the kind the table above names.
T5.AC5: A test runs every kind `classify` can return (`timeout`, `non_json`, `auth_failed`, `scope_missing`, `rate_limited`, `transient`, `failed`), `incomplete` and `_NO_CALL` through `approver_snapshot` and asserts the resulting `role_read_kind` is in `predicates.ROLE_READ_KINDS` and that `audit.line` accepts a warning line carrying it.
T5.AC6: A runner that answers full pages forever stops after at most 10 list calls with state `unreadable`; the test passes a `timeout_for` that calls `CallBudget.spend_shared` for each call (as the cycle's `_tf_shared` does), and then `CallBudget.calls` is unchanged and `shared_calls` rose by the number of calls made.
T5.AC7: With the rule off a `FakeRunner` with an empty script records no call (its `unexpected` list stays empty).
T5.AC8: `bounded_timeout_for` with `total_s` 60 and an injected clock advanced by 35 s per call gives 60 on the first call, 25 on the second and None on the third; a test shows it.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: ee5ac6fec8234f67b65c6935e1b7b998e09b21c3
Diff against the start snapshot: (reviewed tree 72b2b39a7f6132c8a1922f4b5ccb4fb3708217b7; touched files: src/superclaude/cli/issue_watch/github.py, tests/issue_watch/conftest.py, tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json, tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json, tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json, tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json, tests/issue_watch/test_github.py)
diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index cec9ff65b..a1353b047 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -25,6 +25,8 @@ from .predicates import (
     APPROVAL_FIELD_NAME,
     APPROVAL_FIELD_VALUE,
     CLAIM_MARKER,
+    ApproverPolicy,
+    ApproverSnapshot,
     CommentEdit,
     DiscoveredIssue,
     EditEvidence,
@@ -671,6 +673,21 @@ _SHARED_REASONS = {
 """Cycle reason of a failed G1 or G2 reply; anything else is ``gh_auth_failed``."""
 
 
+_ROLE_KINDS = {
+    "timeout": "gh_timeout",
+    "transient": "gh_timeout",
+    "scope_missing": "failed",
+    "failed": "failed",
+    "auth_failed": "auth_failed",
+    "rate_limited": "rate_limited",
+    "non_json": "non_json",
+    "incomplete": "incomplete",
+    "budget_exhausted": "budget_exhausted",
+    "cannot_list": "cannot_list",
+}
+"""Closed role read kind of every kind a role read can return (unknown: ``failed``)."""
+
+
 class _Malformed(Exception):
     """Raised inside a parser when an ok reply has a shape the read rejects."""
 
@@ -818,6 +835,138 @@ def _rest_read(
     return Read(None, incomplete, "incomplete")
 
 
+ROLE_READ_TOTAL_S = 60
+"""Total seconds one role read (both lists) may take, in the watcher and the verbs."""
+
+ROLE_UNREADABLE_REASON = "approver_roles_unreadable"
+
+_CANNOT_LIST_RE = re.compile(r"HTTP 40[34]\b")
+"""A plain 403 (no rate-limit text, so not ``rate_limited``) or a 404 on the list."""
+
+
+def _role_on_fail(reply: Reply) -> Read:
+    """Map a failed role-list reply; a plain 403 or 404 means the list is not allowed."""
+    if reply.kind == "failed" and _CANNOT_LIST_RE.search(reply.result.stderr):
+        return Read(None, "cannot_list", "cannot_list", retry_after(reply.result))
+    return _failed(reply, ROLE_UNREADABLE_REASON)
+
+
+def _role_row(item: dict) -> int | None:
+    """The id of a qualifying row, None for another kind of holder, else malformed.
+
+    ``role_name`` must be a non-empty string on every row. A present ``permissions``
+    boolean that is false for the matching role contradicts the row; an absent
+    (null) one is no information.
+    """
+    role = item.get("role_name")
+    if not isinstance(role, str) or not role:
+        raise _Malformed
+    perms = item.get("permissions")
+    perms = {} if perms is None else _obj(perms)
+    for key in ("admin", "maintain"):
+        flag = perms.get(key)
+        _check(flag is None or isinstance(flag, bool))
+        _check(not (role == key and flag is False))
+    if item.get("type") != "User" or role not in ROLE_PERMISSIONS:
+        return None
+    return item["id"]
+
+
+def _role_result(read: Read) -> Read:
+    """Put a failed read's kind through ``_ROLE_KINDS``; a good read passes through."""
+    if read.value is not None:
+        return read
+    kind = _ROLE_KINDS.get(read.kind, "failed")
+    return Read(None, read.reason, kind, read.retry_after_s)
+
+
+def repo_role_holders(
+    runner: Runner, timeout_for: Callable[[], float | None], *, repo: str
+) -> Read:
+    """The ids of the users holding maintain or admin on ``repo`` (a ``frozenset``).
+
+    Two paged reads (``maintain``, then ``admin``) over shared calls (no per-issue
+    budget). Any failure stops at once and gives a failed ``Read`` whose kind is in
+    ``ROLE_READ_KINDS``; no id of a failed read is returned.
+    """
+    holders: set[int] = set()
+    for permission in ROLE_PERMISSIONS:
+        read = _rest_read(
+            runner,
+            None,
+            timeout_for,
+            lambda page, p=permission: argv_role_holders(repo, p, page),
+            _role_row,
+            ROLE_UNREADABLE_REASON,
+            ROLE_UNREADABLE_REASON,
+            False,
+            on_fail=_role_on_fail,
+            include_headers=True,
+        )
+        if read.value is None:
+            return _role_result(read)
+        holders.update(read.value)  # type: ignore[arg-type]
+    return Read(frozenset(holders))
+
+
+def approver_snapshot(
+    policy: ApproverPolicy,
+    runner: Runner,
+    timeout_for: Callable[[], float | None],
+    *,
+    now: datetime,
+) -> ApproverSnapshot:
+    """Read the role holders once when the policy's role rule is on.
+
+    Rule off: no call, state ``off``. Otherwise state ``ok`` with the holders, or
+    ``rate_limited`` (with ``wait_s``) or ``unreadable`` (with the closed kind).
+    """
+    if policy.role_rule == "off":
+        return ApproverSnapshot(policy)
+    read = repo_role_holders(runner, timeout_for, repo=policy.repo)
+    if read.value is not None:
+        return ApproverSnapshot(
+            policy,
+            role_ids=read.value,
+            role_state="ok",
+            read_at=now,  # type: ignore[arg-type]
+        )
+    if read.kind == "rate_limited":
+        wait = read.retry_after_s
+        if wait is None or not 1 <= wait <= RATE_LIMIT_MAX_WAIT_S:
+            wait = RATE_LIMIT_MAX_WAIT_S
+        return ApproverSnapshot(
+            policy, role_state="rate_limited", role_read_kind=read.kind, wait_s=wait
+        )
+    return ApproverSnapshot(policy, role_state="unreadable", role_read_kind=read.kind)
+
+
+def bounded_timeout_for(
+    timeout_for: Callable[[], float | None],
+    now: Callable[[], datetime],
+    total_s: float,
+) -> Callable[[], float | None]:
+    """A timeout function that stops allowing calls ``total_s`` after its first use.
+
+    The start is taken at the first call. Elapsed time is checked first, so a
+    spent budget never calls ``timeout_for``; otherwise the smaller of its answer
+    and the time left is returned.
+    """
+    start: list[datetime] = []
+
+    def bounded() -> float | None:
+        current = now()
+        if not start:
+            start.append(current)
+        left = total_s - (current - start[0]).total_seconds()
+        if left <= 0:
+            return None
+        allowed = timeout_for()
+        return None if allowed is None else min(allowed, left)
+
+    return bounded
+
+
 def _errors_kind(result: CommandResult) -> str:
     """Kind of an exit-0 GraphQL reply that carries an ``errors`` list."""
     types = _graphql_error_types(result.stdout)
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 914a301e0..d97e0ea06 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -373,6 +373,28 @@ def load_fixture(name: str) -> dict:
     return json.loads(path.read_text(encoding="utf-8"))
 
 
+def role_reply(
+    rows: object,
+    headers: list[str] | None = None,
+    *,
+    argv: tuple[str, ...] = (),
+    status: str = "HTTP/2.0 200 OK",
+    returncode: int = 0,
+    stderr: str = "",
+) -> CommandResult:
+    """A scripted collaborator-list reply for ``FakeRunner``.
+
+    ``rows`` is the JSON body (a list of rows). ``headers`` None gives the bare body;
+    a list of ``Name: value`` lines gives the ``--include`` layout (status line,
+    headers, blank line, body) the role read asks for.
+    """
+    body = json.dumps(rows)
+    if headers is not None:
+        head = "".join(f"{h}\n" for h in headers)
+        body = f"{status}\n{head}\n{body}"
+    return result(stdout=body, stderr=stderr, returncode=returncode, argv=argv)
+
+
 def _stamp(value: object) -> object:
     """A ``datetime`` as the ``...Z`` text gh gives; any other value unchanged."""
     return format_utc(value) if isinstance(value, datetime) else value
diff --git a/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json b/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json
new file mode 100644
index 000000000..05a47ee58
--- /dev/null
+++ b/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json
@@ -0,0 +1,15 @@
+{
+  "_assumed_shape": true,
+  "source": "Observed once on 2026-12-03 on one organization repository with the host gh credential (issue 753, owner-decisions.md 'Second answers'): row shape id, type, role_name, permissions{admin, maintain, pull, push, triage}. UNVERIFIED for personal repositories and large rosters.",
+  "note": "The permission=admin read: the admin row that the maintain read returned as well.",
+  "payload": [
+    {
+      "login": "admin-one",
+      "id": 22,
+      "type": "User",
+      "site_admin": false,
+      "role_name": "admin",
+      "permissions": {"admin": true, "maintain": true, "push": true, "triage": true, "pull": true}
+    }
+  ]
+}
diff --git a/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json b/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json
new file mode 100644
index 000000000..7003c4f47
--- /dev/null
+++ b/tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json
@@ -0,0 +1,23 @@
+{
+  "_assumed_shape": true,
+  "source": "Observed once on 2026-12-03 on one organization repository with the host gh credential (issue 753, owner-decisions.md 'Second answers'): row shape id, type, role_name, permissions{admin, maintain, pull, push, triage}. UNVERIFIED for personal repositories and large rosters.",
+  "note": "The permission=maintain read also returns the admin row (maintain and above).",
+  "payload": [
+    {
+      "login": "maintainer-one",
+      "id": 21,
+      "type": "User",
+      "site_admin": false,
+      "role_name": "maintain",
+      "permissions": {"admin": false, "maintain": true, "push": true, "triage": true, "pull": true}
+    },
+    {
+      "login": "admin-one",
+      "id": 22,
+      "type": "User",
+      "site_admin": false,
+      "role_name": "admin",
+      "permissions": {"admin": true, "maintain": true, "push": true, "triage": true, "pull": true}
+    }
+  ]
+}
diff --git a/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json b/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json
new file mode 100644
index 000000000..c51fb40dc
--- /dev/null
+++ b/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json
@@ -0,0 +1,7 @@
+{
+  "_assumed_shape": true,
+  "source": "docs/designs/issue-watcher.md section 15 (gh stderr substrings) and issue 753 section 3.3: a plain HTTP 403 without rate-limit text on the collaborator list: UNVERIFIED",
+  "note": "The stderr text is assumed, not captured.",
+  "exit": 1,
+  "stderr": "gh: Must have push access to view repository collaborators. (HTTP 403)\n"
+}
diff --git a/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json b/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json
new file mode 100644
index 000000000..b01ed3c63
--- /dev/null
+++ b/tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json
@@ -0,0 +1,7 @@
+{
+  "_assumed_shape": true,
+  "source": "docs/designs/issue-watcher.md section 15 (gh stderr substrings) and issue 753 section 3.3: HTTP 404 on the collaborator list: UNVERIFIED",
+  "note": "The stderr text is assumed, not captured.",
+  "exit": 1,
+  "stderr": "gh: Not Found (HTTP 404)\n"
+}
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 76cf322b5..50b428015 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -10,15 +10,18 @@ from __future__ import annotations
 
 import json
 import re
+from dataclasses import replace
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import github
+from superclaude.cli.issue_watch import audit, github
 from superclaude.cli.issue_watch.predicates import (
     ADVANCE_MARKER_PREFIX,
     CLAIM_MARKER,
+    ROLE_READ_KINDS,
+    ApproverPolicy,
     CommentEdit,
     DiscoveredIssue,
     EditEvidence,
@@ -32,7 +35,7 @@ from superclaude.cli.issue_watch.predicates import (
     approval_of,
 )
 
-from .conftest import FakeRunner, result
+from .conftest import FakeRunner, load_fixture, result, role_reply
 
 FIXTURES = Path(__file__).parent / "fixtures" / "_assumed_shape"
 NOW = datetime(2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc)
@@ -706,7 +709,7 @@ def test_user_reads_login_id_and_date_from_the_g1_fixture__fr002(fake_runner) ->
 def test_every_assumed_shape_fixture_parses_and_is_labelled() -> None:
     """Stands in for the check-json hook that is not installed locally."""
     files = sorted(FIXTURES.glob("*.json"))
-    assert len(files) == 21  # the two launch replies of the live test are captured
+    assert len(files) == 25  # the two launch replies of the live test are captured
     for path in files:
         data = json.loads(path.read_text(encoding="utf-8"))
         assert data["_assumed_shape"] is True, path.name
@@ -2742,3 +2745,299 @@ def test_rest_read_include_headers_failure_keeps_retry_after(fake_runner) -> Non
         include_headers=True,
     )
     assert (got.reason, got.kind, got.retry_after_s) == ("u", "rate_limited", 120)
+
+
+# --- repo_role_holders, approver_snapshot and bounded_timeout_for (issue 753, Task 5) ---
+
+ROLE_REPO = "IronbellyOrg/IronClaude"
+INCLUDE_JSON = ["Content-Type: application/json"]
+
+
+def _policy(rule: str = "on") -> ApproverPolicy:
+    return ApproverPolicy(
+        ROLE_REPO, frozenset(), frozenset(), frozenset(), role_rule=rule
+    )
+
+
+def _role_row(i: int, role: object = "maintain", type_: str = "User", **perms) -> dict:
+    """One collaborator row in the observed shape (``permissions`` only when given)."""
+    row = {"login": f"user-{i}", "id": i, "type": type_, "role_name": role}
+    if perms:
+        row["permissions"] = perms
+    return row
+
+
+def _role_script(maintain=(), admin=()) -> dict:
+    """Script the two lists; a page is rows (an ``--include`` reply) or a result."""
+    script = {}
+    for permission, pages in (("maintain", maintain), ("admin", admin)):
+        for p, page in enumerate(pages, start=1):
+            argv = tuple(github.argv_role_holders(ROLE_REPO, permission, p))
+            if isinstance(page, list):
+                script[argv] = role_reply(page, INCLUDE_JSON, argv=argv)
+            else:
+                script[argv] = replace(page, argv=argv)
+    return script
+
+
+def _snapshot(fake_runner, maintain=(), admin=(), tf=timeout):
+    runner = fake_runner(_role_script(maintain, admin))
+    snap = github.approver_snapshot(_policy(), runner, tf, now=NOW)
+    return snap, runner
+
+
+def test_role_fixtures_follow_the_observed_shape_and_union_one_id_per_person(
+    fake_runner,
+) -> None:
+    maintain = load_fixture("gh_collaborators_maintain_with_admin.json")["payload"]
+    admin = load_fixture("gh_collaborators_admin.json")["payload"]
+    for row in maintain + admin:
+        assert set(row["permissions"]) == {
+            "admin",
+            "maintain",
+            "pull",
+            "push",
+            "triage",
+        }
+    snap, runner = _snapshot(fake_runner, [maintain], [admin])
+    assert (snap.role_state, snap.role_ids) == ("ok", frozenset({21, 22}))
+    assert snap.read_at == NOW
+    assert len(runner.calls) == 2
+
+
+def test_role_snapshot_unions_the_two_reads__t_role(fake_runner) -> None:
+    snap, _ = _snapshot(
+        fake_runner,
+        [[_role_row(11), _role_row(12)]],
+        [[_role_row(12, "admin"), _role_row(13, "admin")]],
+    )
+    assert (snap.role_state, snap.role_ids) == ("ok", frozenset({11, 12, 13}))
+    assert snap.role_read_kind is None
+
+
+@pytest.mark.parametrize(
+    "row",
+    [
+        _role_row(11, "write"),
+        _role_row(11, "triage"),
+        _role_row(11, "custom-role"),
+        _role_row(11, "maintain", "Bot"),
+        _role_row(11, "admin", "Organization"),
+    ],
+)
+def test_role_non_holders_are_not_in_the_set__t_role(fake_runner, row) -> None:
+    snap, _ = _snapshot(fake_runner, [[row, _role_row(12)]], [[]])
+    assert snap.role_ids == frozenset({12})
+
+
+def test_role_row_without_the_optional_boolean_is_a_holder__t_role(
+    fake_runner,
+) -> None:
+    rows = [_role_row(11, admin=None), _role_row(12, maintain=None, admin=False)]
+    snap, _ = _snapshot(fake_runner, [rows], [[]])
+    assert snap.role_ids == frozenset({11, 12})
+
+
+@pytest.mark.parametrize(
+    "row",
+    [
+        _role_row(11, "maintain", maintain=False),
+        _role_row(11, "admin", admin=False),
+        _role_row(11, None),
+        _role_row(11, ""),
+        _role_row(11, 5),
+        {"id": 11, "type": "User"},
+        _role_row(True),
+        _role_row(None),
+        _role_row(11, "maintain", maintain="yes"),
+    ],
+)
+def test_role_contradictory_or_incomplete_row_makes_it_unreadable__t_role(
+    fake_runner, row
+) -> None:
+    snap, _ = _snapshot(fake_runner, [[_role_row(12), row]], [[]])
+    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "non_json")
+    assert snap.role_ids is None
+
+
+def test_role_page_two_transient_failure_drops_page_one__t_fail(fake_runner) -> None:
+    full = [_role_row(i) for i in range(1, 101)]
+    stderr = load_fixture("gh_stderr_http_502.json")["stderr"]
+    snap, runner = _snapshot(
+        fake_runner, [full, result(stderr=stderr, returncode=1)], [[_role_row(500)]]
+    )
+    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "gh_timeout")
+    assert snap.role_ids is None
+    assert len(runner.calls) == 2  # the failed read stops at once
+
+
+def test_role_five_full_pages_are_incomplete__t_fail(fake_runner) -> None:
+    pages = [[_role_row(p * 1000 + i + 1) for i in range(100)] for p in range(5)]
+    snap, runner = _snapshot(fake_runner, pages)
+    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "incomplete")
+    assert len(runner.calls) == github.PAGE_CAP
+
+
+@pytest.mark.parametrize(
+    ("fixture", "kind"),
+    [
+        ("gh_stderr_auth_401.json", "auth_failed"),
+        ("gh_stderr_http_403_plain.json", "cannot_list"),
+        ("gh_stderr_http_404.json", "cannot_list"),
+        ("gh_stderr_scope_read_project.json", "failed"),
+    ],
+)
+def test_role_stderr_fixtures_map_to_the_closed_kind__t_fail(
+    fake_runner, fixture, kind
+) -> None:
+    stderr = load_fixture(fixture)["stderr"]
+    snap, _ = _snapshot(fake_runner, [result(stderr=stderr, returncode=1)])
+    assert (snap.role_state, snap.role_read_kind) == ("unreadable", kind)
+    assert snap.wait_s is None
+
+
+RATE_STDERR = "gh: API rate limit exceeded (HTTP 403)"
+
+
+@pytest.mark.parametrize(
+    ("status", "stderr", "headers", "wait"),
+    [
+        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 120"], 120),
+        ("HTTP/2.0 403 Forbidden", RATE_STDERR, None, 3600),
+        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 99999"], 3600),
+        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 0"], 3600),
+        (
+            "HTTP/2.0 429 Too Many Requests",
+            "gh: rate limit (HTTP 429)",
+            ["Retry-After: 120"],
+            120,
+        ),
+    ],
+)
+def test_role_rate_limit_wait_comes_from_retry_after__t_fail(
+    fake_runner, status, stderr, headers, wait
+) -> None:
+    reply = role_reply(
+        {"message": "API rate limit exceeded"},
+        headers,
+        status=status,
+        returncode=1,
+        stderr=stderr,
+    )
+    snap, _ = _snapshot(fake_runner, [reply])
+    assert snap.role_state == "rate_limited"
+    assert (snap.role_read_kind, snap.wait_s) == ("rate_limited", wait)
+
+
+def test_role_timeout_non_json_repeat_and_redirect_give_their_kinds__t_fail(
+    fake_runner,
+) -> None:
+    redirect = result(stdout="HTTP/2.0 302 Found\nLocation: https://x\n\n")
+    cases = [
+        (result(timed_out=True), "gh_timeout"),
+        (result(stdout="not json"), "non_json"),
+        ([_role_row(5), _role_row(5)], "incomplete"),
+        (redirect, "non_json"),
+    ]
+    for page, kind in cases:
+        snap, _ = _snapshot(fake_runner, [page])
+        assert (snap.role_state, snap.role_read_kind) == ("unreadable", kind)
+
+
+def test_role_every_kind_maps_into_the_closed_set_and_audits__t_fail(
+    fake_runner,
+) -> None:
+    assert set(github._ROLE_KINDS.values()) <= ROLE_READ_KINDS
+    pages = {
+        "timeout": result(timed_out=True),
+        "non_json": result(stdout="not json"),
+        "auth_failed": result(stderr="gh: HTTP 401", returncode=1),
+        "scope_missing": result(stderr="needs read:project", returncode=1),
+        "rate_limited": result(stderr=RATE_STDERR, returncode=1),
+        "transient": result(stderr="gh: HTTP 502", returncode=1),
+        "failed": result(stderr="boom", returncode=1),
+        "incomplete": [_role_row(5), _role_row(5)],
+    }
+    assert set(github._ROLE_KINDS) >= set(pages)
+    snaps = {k: _snapshot(fake_runner, [page])[0] for k, page in pages.items()}
+    snaps["budget_exhausted"], _ = _snapshot(fake_runner, [], tf=lambda: None)
+    snaps["cannot_list"], _ = _snapshot(
+        fake_runner, [result(stderr="gh: HTTP 404", returncode=1)]
+    )
+    for name, snap in snaps.items():
+        assert snap.role_read_kind in ROLE_READ_KINDS, name
+        built = audit.warning_line(
+            ts="2026-11-07T12:00:00Z",
+            host="box1",
+            login="octo",
+            cycle_id="c" * 32,
+            dry_run=False,
+            reason="approver_roles_unreadable",
+            role_read_kind=snap.role_read_kind,
+        )
+        assert built["role_read_kind"] == snap.role_read_kind, name
+    assert snaps["budget_exhausted"].role_read_kind == "budget_exhausted"
+    assert snaps["scope_missing"].role_read_kind == "failed"
+    assert snaps["transient"].role_read_kind == "gh_timeout"
+    unknown = github._role_result(github.Read(None, "x", "brand_new"))
+    assert unknown.kind == "failed"
+
+
+def test_role_endless_full_pages_stop_and_use_only_shared_calls__t_cost(
+    fake_runner,
+) -> None:
+    def endless(argv, cwd):
+        page = int(next(a for a in argv if a.startswith("page=")).split("=")[1])
+        rows = [_role_row(page * 1000 + i) for i in range(100)]
+        return role_reply(rows, INCLUDE_JSON, argv=tuple(argv))
+
+    script = {
+        tuple(github.argv_role_holders(ROLE_REPO, perm, p)): endless
+        for perm in github.ROLE_PERMISSIONS
+        for p in range(1, github.PAGE_CAP + 1)
+    }
+    runner = fake_runner(script)
+    budget = github.CallBudget()
+
+    def tf() -> float:
+        budget.spend_shared()
+        return 30.0
+
+    snap = github.approver_snapshot(_policy(), runner, tf, now=NOW)
+    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "incomplete")
+    assert len(runner.calls) <= 2 * github.PAGE_CAP
+    assert budget.calls == 0
+    assert budget.shared_calls == len(runner.calls)
+
+
+def test_role_rule_off_makes_no_call__t_role(fake_runner) -> None:
+    runner = fake_runner({})
+    snap = github.approver_snapshot(_policy("off"), runner, timeout, now=NOW)
+    assert (snap.role_state, snap.role_ids, snap.role_read_kind) == ("off", None, None)
+    assert runner.calls == [] and runner.unexpected == []
+
+
+def test_bounded_timeout_for_stops_after_the_total__t_cost() -> None:
+    clock = {"t": NOW}
+
+    def now() -> datetime:
+        current = clock["t"]
+        clock["t"] = current + timedelta(seconds=35)
+        return current
+
+    asked: list[int] = []
+
+    def inner() -> float:
+        asked.append(1)
+        return 100.0
+
+    bounded = github.bounded_timeout_for(inner, now, 60)
+    assert github.ROLE_READ_TOTAL_S == 60
+    assert [bounded(), bounded(), bounded()] == [60, 25, None]
+    assert len(asked) == 2  # a spent budget never reaches timeout_for
+
+
+def test_bounded_timeout_for_passes_on_a_none_and_a_smaller_timeout() -> None:
+    fixed = lambda: NOW  # noqa: E731
+    assert github.bounded_timeout_for(lambda: None, fixed, 60)() is None
+    assert github.bounded_timeout_for(lambda: 12.0, fixed, 60)() == 12.0

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff adds to github.py only new symbols (_ROLE_KINDS, _role_row, _role_on_fail, _role_result, repo_role_holders, approver_snapshot, bounded_timeout_for, ROLE_READ_TOTAL_S, ROLE_UNREADABLE_REASON, _CANNOT_LIST_RE); no existing symbol's definition, signature or behaviour changed. conftest.py gains a role_reply helper and the fixture-count pin in test_github.py (21 to 25) changes because four fixtures were added. No existing dependent is affected; Tasks 7, 8, 9 and 11 later call approver_snapshot and bounded_timeout_for.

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
