9d86ede6241d7fbae655d57731a753898f31b9a7
Review one task for spec compliance.

Task brief: ## Task 4: Add `argv_role_holders` with the header option and the three additive `_rest_read` parameters

Edit `src/superclaude/cli/issue_watch/github.py`, `tests/issue_watch/test_github.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_no_text.py`. Source sections: 4.2, DD-6, DD-7, FR-001, FR-002, NFR-001, part 3 (F-02); T-ARGV.

- Add `ROLE_PERMISSIONS = ("maintain", "admin")` and `argv_role_holders(repo: str, permission: str, page: int) -> list[str]` built like `_argv_rest_page` (about lines 310-326): `gh api --method GET repos/<repo>/collaborators -F permission=<p> -F affiliation=all -F per_page=100 -F page=<n> --include --jq <projection>`. `--include` sits directly before `--jq`, so `--jq` and its filter stay the last two arguments. The projection maps each row to `id`, `type`, `role_name` and `permissions.admin` and `permissions.maintain` (an absent optional boolean stays `null`, so absent and `false` stay different); it maps fields and never filters rows, because `_rest_read` treats a page shorter than `PAGE_SIZE` as the last page (about line 763). `repo` goes through `_repo_arg`; a `permission` outside `ROLE_PERMISSIONS` or a bad `page` raises `ValueError`.
- Change `_rest_read` (about lines 729-765) to accept `budget: CallBudget | None`, a keyword `on_fail: Callable[[Reply], Read] | None = None` and a keyword `include_headers: bool = False` that it passes to `_call` (which already forwards it to `classify`, about lines 694-714). With `budget=None` no per-issue call is spent; with `on_fail` set it replaces `_failed(reply, unreadable)` for a non-`ok` reply; with `include_headers` the header block is split from the body and `_failed` keeps recovering `Retry-After` from the reply through `retry_after(...)` (about lines 533-535). Every existing caller passes none of the three and behaves exactly as before.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T4.AC1: `argv_role_holders("IronbellyOrg/IronClaude", "maintain", 1)` carries `--method GET`, the configured repo, `--include` immediately before `--jq`, and no free-text field in its projection; `argv_role_holders("bad repo", "admin", 1)` and `argv_role_holders(repo, "write", 1)` raise `ValueError`.
T4.AC2: The argv scan in `tests/issue_watch/test_security_invariants.py` (the list of builders near line 763, and the path pattern `_REST_PATH` at about lines 90-92 that today accepts only issue paths) is extended with the path form `repos/<repo>/collaborators` and the `--include` option, includes the new builder and accepts it as an allowed REST read while still rejecting a bad repo or a write verb; `tests/issue_watch/test_no_text.py` accepts its projection as a no-text read.
T4.AC3: `src/superclaude/cli/issue_pipeline/reads.py` also calls `_rest_read` (for the stage evidence reads); it is not edited and `tests/issue_pipeline/test_reads.py` passes unchanged.
T4.AC4: Every existing `_rest_read` test in `tests/issue_watch/test_github.py` passes unchanged. New tests show that `_rest_read(..., budget=None, ...)` leaves a `CallBudget`'s `calls` at 0, that `on_fail` receives the failing `Reply`, and that with `include_headers=True` a scripted reply in the `--include` layout (status line, headers, blank line, JSON body) parses to the same items as the bare body and a failing reply of that layout yields `retry_after_s` from its `Retry-After` header.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 9d86ede6241d7fbae655d57731a753898f31b9a7
Diff against the start snapshot: (reviewed tree 84519077d7c389753118cc0950011552d380c577; touched files: src/superclaude/cli/issue_watch/github.py, tests/issue_watch/test_github.py, tests/issue_watch/test_no_text.py, tests/issue_watch/test_security_invariants.py)
diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index ad6b3c3d7..cec9ff65b 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -339,6 +339,44 @@ def argv_comments(
     return _argv_rest_page(n, "comments", page, jq, repo)
 
 
+ROLE_PERMISSIONS = ("maintain", "admin")
+"""The two ``permission`` filters of the collaborator list (maintain and above)."""
+
+ROLE_HOLDERS_JQ = (
+    "[.[] | {id, type, role_name, "
+    "permissions: {admin: .permissions.admin, maintain: .permissions.maintain}}]"
+)
+"""Role read projection: maps fields only, never filters rows (a short page ends paging)."""
+
+
+def argv_role_holders(repo: str, permission: str, page: int) -> list[str]:
+    """One page of the collaborators of ``repo`` holding ``permission`` or above.
+
+    ``--include`` sits directly before ``--jq`` so a rate-limited reply keeps its
+    ``Retry-After`` header; ``--jq`` and its filter stay the last two arguments.
+    """
+    if permission not in ROLE_PERMISSIONS:
+        raise ValueError("invalid permission")
+    return [
+        "gh",
+        "api",
+        "--method",
+        "GET",
+        f"repos/{_repo_arg(repo)}/collaborators",
+        "-F",
+        f"permission={permission}",
+        "-F",
+        "affiliation=all",
+        "-F",
+        f"per_page={PAGE_SIZE}",
+        "-F",
+        f"page={_page_arg(page)}",
+        "--include",
+        "--jq",
+        ROLE_HOLDERS_JQ,
+    ]
+
+
 def _argv_graphql(
     query: str, n: object, after: str | None, repo: str = REPO
 ) -> list[str]:
@@ -728,24 +766,39 @@ _SHARED_NO_CALL = Read(None, "gh_timeout", "timeout")
 
 def _rest_read(
     runner: Runner,
-    budget: CallBudget,
+    budget: CallBudget | None,
     timeout_for: Callable[[], float | None],
     argv_for_page: Callable[[int], list[str]],
     parse: Callable[[dict], object | None],
     unreadable: str,
     incomplete: str,
     reserved: bool,
+    *,
+    on_fail: Callable[[Reply], Read] | None = None,
+    include_headers: bool = False,
 ) -> Read:
-    """Page a G3 or G4 read (design 8.2 table, DF-19); ``parse`` None drops an item."""
+    """Page a G3 or G4 read (design 8.2 table, DF-19); ``parse`` None drops an item.
+
+    ``budget`` None spends no per-issue call; ``on_fail`` replaces the failure
+    result of a non-``ok`` reply; ``include_headers`` splits an ``--include``
+    header block from the body.
+    """
     values: list[object] = []
     seen: set[int] = set()
     for page in range(1, PAGE_CAP + 1):
         reply = _call(
-            runner, budget, timeout_for, argv_for_page(page), reserved=reserved
+            runner,
+            budget,
+            timeout_for,
+            argv_for_page(page),
+            reserved=reserved,
+            include_headers=include_headers,
         )
         if reply is None:
             return _NO_CALL
         if reply.kind != "ok":
+            if on_fail is not None:
+                return on_fail(reply)
             return _failed(reply, unreadable)
         try:
             items = _list(reply.payload)
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index bf8287042..76cf322b5 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -2576,3 +2576,169 @@ def test_graphql_odd_end_cursor_on_the_last_page_is_still_complete__df19(
     runner = fake_runner(cursor_script(argv_for, [page([node(1)], False, "a b")]))
     got = read(runner, github.CallBudget(), 42, timeout)
     assert got.reason is None
+
+
+# --- role holders argv and the additive _rest_read parameters (issue 753, Task 4) ---
+
+
+def _role_page(argv_for, pages):
+    return {
+        tuple(argv_for(p)): ok(items, tuple(argv_for(p)))
+        for p, items in enumerate(pages, start=1)
+    }
+
+
+def _include_reply(status: str, headers: list[str], body: str, argv, rc=0):
+    head = "".join(f"{h}\n" for h in headers)
+    return result(stdout=f"{status}\n{head}\n{body}", returncode=rc, argv=argv)
+
+
+def test_role_holders_argv_is_literal_with_include_before_jq__t_argv() -> None:
+    argv = github.argv_role_holders("IronbellyOrg/IronClaude", "maintain", 1)
+    assert argv == [
+        "gh",
+        "api",
+        "--method",
+        "GET",
+        "repos/IronbellyOrg/IronClaude/collaborators",
+        "-F",
+        "permission=maintain",
+        "-F",
+        "affiliation=all",
+        "-F",
+        "per_page=100",
+        "-F",
+        "page=1",
+        "--include",
+        "--jq",
+        github.ROLE_HOLDERS_JQ,
+    ]
+    assert argv.index("--include") == argv.index("--jq") - 1
+    assert argv[-2] == "--jq"
+    for word in ("title", "body", "text", "message"):
+        assert word not in github.ROLE_HOLDERS_JQ
+    # The projection maps fields and never filters rows.
+    assert "select(" not in github.ROLE_HOLDERS_JQ
+    assert github.ROLE_PERMISSIONS == ("maintain", "admin")
+
+
+@pytest.mark.parametrize(
+    ("repo", "permission", "page"),
+    [
+        ("bad repo", "admin", 1),
+        ("IronbellyOrg/IronClaude", "write", 1),
+        ("IronbellyOrg/IronClaude", "admin", 0),
+        ("IronbellyOrg/IronClaude", "admin", 6),
+        ("IronbellyOrg/IronClaude", "admin", True),
+    ],
+)
+def test_role_holders_argv_rejects_bad_input(repo, permission, page) -> None:
+    with pytest.raises(ValueError):
+        github.argv_role_holders(repo, permission, page)
+
+
+def test_rest_read_with_no_budget_spends_no_per_issue_call(fake_runner) -> None:
+    def argv_for(page):
+        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)
+
+    runner = fake_runner(_role_page(argv_for, [[{"id": 1}, {"id": 2}]]))
+    got = github._rest_read(
+        runner, None, timeout, argv_for, lambda i: i["id"], "u", "i", False
+    )
+    assert (got.value, got.kind) == ((1, 2), "ok")
+    assert len(runner.calls) == 1
+    # The same read with a budget spends one per-issue call; with None it spends none.
+    budget = github.CallBudget()
+    github._rest_read(
+        runner, budget, timeout, argv_for, lambda i: i["id"], "u", "i", False
+    )
+    assert budget.calls == 1
+    assert budget.shared_calls == 0
+
+
+def test_rest_read_on_fail_receives_the_failing_reply(fake_runner) -> None:
+    def argv_for(page):
+        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)
+
+    argv = tuple(argv_for(1))
+    runner = fake_runner({argv: result(stderr="gh: HTTP 404", returncode=1, argv=argv)})
+    seen: list[github.Reply] = []
+
+    def on_fail(reply):
+        seen.append(reply)
+        return github.Read(None, "mapped", "mapped")
+
+    got = github._rest_read(
+        runner, None, timeout, argv_for, lambda i: i, "u", "i", False, on_fail=on_fail
+    )
+    assert (got.reason, got.kind) == ("mapped", "mapped")
+    assert len(seen) == 1 and seen[0].kind == "failed"
+    assert "HTTP 404" in seen[0].result.stderr
+
+
+def test_rest_read_include_headers_parses_the_same_items_as_the_bare_body(
+    fake_runner,
+) -> None:
+    items = [{"id": 5}, {"id": 6}]
+
+    def argv_for(page):
+        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)
+
+    argv = tuple(argv_for(1))
+    layout = _include_reply(
+        "HTTP/2.0 200 OK", ["Content-Type: application/json"], json.dumps(items), argv
+    )
+    with_headers = github._rest_read(
+        fake_runner({argv: layout}),
+        None,
+        timeout,
+        argv_for,
+        lambda i: i["id"],
+        "u",
+        "i",
+        False,
+        include_headers=True,
+    )
+    bare = github._rest_read(
+        fake_runner({argv: ok(items, argv)}),
+        None,
+        timeout,
+        argv_for,
+        lambda i: i["id"],
+        "u",
+        "i",
+        False,
+    )
+    assert with_headers.value == bare.value == (5, 6)
+
+
+def test_rest_read_include_headers_failure_keeps_retry_after(fake_runner) -> None:
+    def argv_for(page):
+        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)
+
+    argv = tuple(argv_for(1))
+    reply = _include_reply(
+        "HTTP/2.0 403 Forbidden",
+        ["Retry-After: 120"],
+        '{"message": "API rate limit exceeded"}',
+        argv,
+        rc=1,
+    )
+    reply = result(
+        stdout=reply.stdout,
+        stderr="gh: API rate limit exceeded (HTTP 403)",
+        returncode=1,
+        argv=argv,
+    )
+    got = github._rest_read(
+        fake_runner({argv: reply}),
+        None,
+        timeout,
+        argv_for,
+        lambda i: i,
+        "u",
+        "i",
+        False,
+        include_headers=True,
+    )
+    assert (got.reason, got.kind, got.retry_after_s) == ("u", "rate_limited", 120)
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index d9ed0382e..073eea836 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -819,12 +819,14 @@ def _every_builder_argv() -> list[list[str]]:
         argvs.append(github.argv_edits(7, after))
         argvs.append(github.argv_project_items(7, after))
     argvs.append(github.argv_reread(7))
+    for permission in github.ROLE_PERMISSIONS:
+        argvs.append(github.argv_role_holders(github.REPO, permission, 1))
     return argvs
 
 
 def test_no_argv_builder_asks_gh_for_text():
     argvs = _every_builder_argv()
-    assert len(argvs) == 2 + 2 * github.PAGE_CAP + 4 + 1
+    assert len(argvs) == 2 + 2 * github.PAGE_CAP + 4 + 1 + len(github.ROLE_PERMISSIONS)
     for argv in argvs:
         assert text_requests(argv) == [], argv
     # The one allowed use of ``.body`` is the boolean marker test of G4.
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index 882a2bb91..0ac31e256 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -88,7 +88,8 @@ NO_STAGE_PROMPTS = [
 ]
 _TEXT_FIELD = re.compile(r"(?i)\b(?:title|body\w*)\b")
 _REST_PATH = re.compile(
-    r"repos/IronbellyOrg/IronClaude/issues/[1-9][0-9]{0,8}(?:/(?:events|comments))?"
+    r"repos/IronbellyOrg/IronClaude/(?:issues/[1-9][0-9]{0,8}(?:/(?:events|comments))?"
+    r"|collaborators)"
 )
 _QUERIES = (
     "query=" + github.EDITS_QUERY,
@@ -310,6 +311,25 @@ def classify_argv(argv: object, worktree: object) -> str:
     if argv[:2] == ["gh", "api"] and argv[2:4] == ["--method", "GET"]:
         assert _REST_PATH.fullmatch(argv[4]), shown
         assert argv[-2] == "--jq", shown
+        if argv[4].endswith("/collaborators"):
+            # The role read: ``--include`` sits directly before ``--jq`` (it keeps
+            # ``Retry-After``); the filters are fixed and the projection is fixed.
+            assert argv[-3] == "--include" and argv.count("--include") == 1, shown
+            assert argv[-1] == github.ROLE_HOLDERS_JQ, shown
+            assert len(argv) == 16, shown
+            assert argv[5:12] == [
+                "-F",
+                argv[6],
+                "-F",
+                "affiliation=all",
+                "-F",
+                "per_page=100",
+                "-F",
+            ], shown
+            assert argv[6] in ("permission=maintain", "permission=admin"), shown
+            assert re.fullmatch(r"page=[1-5]", argv[12]), shown
+            return "rest"
+        assert "--include" not in argv, shown
         if argv[4].endswith("/comments"):
             assert argv[-1] in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ), shown
         elif argv[4].endswith("/events"):
@@ -773,6 +793,12 @@ def test_every_argv_builder_of_the_package_gives_an_allowed_form(tmp_path):
             expected.append((github.argv_events(n, page), "rest"))
             expected.append((github.argv_comments(n, page), "rest"))
         expected.append((github.argv_reread(n), "rest"))
+        if n == 1:
+            for permission in github.ROLE_PERMISSIONS:
+                for page in range(1, github.PAGE_CAP + 1):
+                    expected.append(
+                        (github.argv_role_holders(FORK, permission, page), "rest")
+                    )
         for cursor in (None, "Y3Vyc29yOnYyOpHOAAAB", "a.b:c-d_e=="):
             expected.append((github.argv_edits(n, cursor), "graphql"))
             expected.append((github.argv_project_items(n, cursor), "graphql"))
@@ -834,6 +860,21 @@ BAD_ARGVS = {
         "--jq",
         github.REREAD_JQ,
     ],
+    "collaborators_write_verb": [
+        "gh",
+        "api",
+        "--method",
+        "PUT",
+        "repos/IronbellyOrg/IronClaude/collaborators",
+        "--include",
+        "--jq",
+        github.ROLE_HOLDERS_JQ,
+    ],
+    "collaborators_of_the_upstream": [
+        *github.argv_role_holders("IronbellyOrg/IronClaude", "admin", 1)[:4],
+        f"repos/{UPSTREAM}/SuperClaude_Framework/collaborators",
+        *github.argv_role_holders("IronbellyOrg/IronClaude", "admin", 1)[5:],
+    ],
     "owner_placeholder": [
         "gh",
         "api",

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff adds argv_role_holders, ROLE_PERMISSIONS and ROLE_HOLDERS_JQ to github.py and gives _rest_read a nullable budget plus keyword-only on_fail and include_headers (all defaulted). Existing dependents not in the diff: src/superclaude/cli/issue_pipeline/reads.py (calls _rest_read with the old arguments, unchanged behaviour; tests/issue_pipeline/test_reads.py exercises it), the other _rest_read callers inside github.py (reread helpers, events, edits; unchanged). The security scan and no-text scan tests are in the diff.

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
