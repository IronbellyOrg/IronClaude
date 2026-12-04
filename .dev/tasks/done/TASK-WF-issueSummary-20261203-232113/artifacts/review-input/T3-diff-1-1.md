diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index f9218f1d7..97fbfb85e 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -379,6 +379,72 @@ def argv_role_holders(repo: str, permission: str, page: int) -> list[str]:
     ]
 
 
+APPROVERS_QUERY = """query($owner: String!, $name: String!, $expr: String!, $ref: String!) {
+  repository(owner: $owner, name: $name) {
+    object(expression: $expr) {
+      ... on Blob { text oid byteSize isBinary isTruncated }
+    }
+    ref(qualifiedName: $ref) { target { oid } }
+  }
+}"""
+"""Approvers list read: the blob text and the branch tip commit in one request."""
+
+_BRANCH_BAD_CHARS = frozenset(":*~^?[\\")
+
+
+def _branch_arg(branch: object) -> str:
+    """Return ``branch`` when it is a plain branch name, else raise ``ValueError``."""
+    if (
+        not isinstance(branch, str)
+        or not branch
+        or branch.startswith(("-", "/", "refs/"))
+        or ".." in branch
+        or any(
+            c.isspace() or ord(c) < 32 or ord(c) == 127 or c in _BRANCH_BAD_CHARS
+            for c in branch
+        )
+    ):
+        raise ValueError("invalid branch")
+    return branch
+
+
+def _path_arg(path: object) -> str:
+    """Return ``path`` when it is a relative file path, else raise ``ValueError``."""
+    if (
+        not isinstance(path, str)
+        or any(part in ("", ".", "..") for part in path.split("/"))
+        or any(ord(c) < 32 or ord(c) == 127 for c in path)
+    ):
+        raise ValueError("invalid path")
+    return path
+
+
+def argv_approvers_source(repo: str, branch: str, path: str) -> list[str]:
+    """One request for the blob at ``path`` on ``branch`` and the branch tip commit.
+
+    Owner, name, branch and path travel as GraphQL variables (``-f`` sends them as
+    plain strings), never inside the query text. The expression always starts with
+    ``refs/heads/``, so a tag or another ref of the same name cannot stand in.
+    """
+    owner, name = _repo_arg(repo).split("/")
+    ref = f"refs/heads/{_branch_arg(branch)}"
+    return [
+        "gh",
+        "api",
+        "graphql",
+        "-f",
+        f"query={APPROVERS_QUERY}",
+        "-f",
+        f"owner={owner}",
+        "-f",
+        f"name={name}",
+        "-f",
+        f"expr={ref}:{_path_arg(path)}",
+        "-f",
+        f"ref={ref}",
+    ]
+
+
 def _argv_graphql(
     query: str, n: object, after: str | None, repo: str = REPO
 ) -> list[str]:
@@ -909,6 +975,82 @@ def repo_role_holders(
     return Read(frozenset(holders))
 
 
+APPROVERS_UNREADABLE_REASON = "approvers_unreadable"
+
+_HEX40_RE = re.compile(r"[0-9a-f]{40}")
+
+
+@dataclass(frozen=True)
+class ApproversBlob:
+    """A good approvers read: the list bytes, the branch tip commit and the blob id."""
+
+    data: bytes
+    commit: str
+    oid: str
+
+
+class _NotFound(Exception):
+    """Raised inside the approvers parser when the repository, branch or file is absent."""
+
+
+def _approvers_blob(body: dict) -> ApproversBlob:
+    repository = _obj(body.get("data")).get("repository")
+    if repository is None:
+        raise _NotFound
+    repository = _obj(repository)
+    ref = repository.get("ref")
+    blob = repository.get("object")
+    if ref is None or blob is None:
+        raise _NotFound
+    commit = _text(_obj(_obj(ref).get("target")).get("oid"))
+    blob = _obj(blob)
+    oid = _text(blob.get("oid"))
+    size = blob.get("byteSize")
+    # An absent key (a directory is not a Blob) is not False, so it fails closed.
+    _check(blob.get("isBinary") is False and blob.get("isTruncated") is False)
+    _check(
+        _HEX40_RE.fullmatch(commit) is not None and _HEX40_RE.fullmatch(oid) is not None
+    )
+    data = _text(blob.get("text")).encode("utf-8")
+    _check(type(size) is int and size == len(data))
+    return ApproversBlob(data, commit, oid)
+
+
+def read_approvers_source(
+    runner: Runner,
+    timeout_for: Callable[[], float | None],
+    *,
+    repo: str,
+    branch: str,
+    path: str,
+) -> Read:
+    """Read the approvers list file from ``branch`` of ``repo`` with one shared call.
+
+    The value of a good read is an ``ApproversBlob``. A failed read has the reason
+    ``approvers_unreadable`` and a closed kind: ``not_found`` (no repository, branch
+    or file), ``malformed`` (a truncated, binary or non-file object, a bad commit or
+    blob id, a size that does not match the text), or the role-read kinds
+    (``gh_timeout``, ``auth_failed``, ``rate_limited``, ``non_json``, ``failed``).
+    No per-issue budget is spent: the caller counts the call with ``spend_shared``.
+    """
+    reply = _call(runner, None, timeout_for, argv_approvers_source(repo, branch, path))
+    if reply is None:
+        return Read(None, APPROVERS_UNREADABLE_REASON, "gh_timeout")
+    if reply.kind != "ok":
+        return _role_result(_failed(reply, APPROVERS_UNREADABLE_REASON))
+    try:
+        body = _obj(reply.payload)
+        if body.get("errors") is not None:
+            return _role_result(
+                Read(None, APPROVERS_UNREADABLE_REASON, _errors_kind(reply.result))
+            )
+        return Read(_approvers_blob(body))
+    except _NotFound:
+        return Read(None, APPROVERS_UNREADABLE_REASON, "not_found")
+    except (_Malformed, ValueError):
+        return Read(None, APPROVERS_UNREADABLE_REASON, "malformed")
+
+
 def approver_snapshot(
     policy: ApproverPolicy,
     runner: Runner,

diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 49922b4d0..a4a09b839 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -3054,3 +3054,219 @@ def test_bounded_timeout_for_passes_on_a_none_and_a_smaller_timeout() -> None:
     fixed = lambda: NOW  # noqa: E731
     assert github.bounded_timeout_for(lambda: None, fixed, 60)() is None
     assert github.bounded_timeout_for(lambda: 12.0, fixed, 60)() == 12.0
+
+
+# --- read_approvers_source (issue 900, Task 3) ---
+
+SRC_REPO = "IronbellyOrg/IronClaude"
+SRC_BRANCH = "integration"
+SRC_PATH = ".github/issue-watch-approvers/IronClaude.txt"
+SRC_COMMIT = "a" * 40
+SRC_OID = "b" * 40
+SRC_TEXT = "# list\n193966884\n7361222\n"
+
+
+def _src_argv() -> tuple[str, ...]:
+    return tuple(github.argv_approvers_source(SRC_REPO, SRC_BRANCH, SRC_PATH))
+
+
+def _src_body(**blob) -> dict:
+    """A good GraphQL reply; keyword arguments replace blob fields."""
+    fields = {
+        "text": SRC_TEXT,
+        "oid": SRC_OID,
+        "byteSize": len(SRC_TEXT.encode()),
+        "isBinary": False,
+        "isTruncated": False,
+    }
+    fields.update(blob)
+    return {
+        "data": {
+            "repository": {
+                "object": fields,
+                "ref": {"target": {"oid": SRC_COMMIT}},
+            }
+        }
+    }
+
+
+def _src_read(fake_runner, reply, tf=lambda: 30.0):
+    argv = _src_argv()
+    if isinstance(reply, (dict, list)):
+        reply = result(stdout=json.dumps(reply), argv=argv)
+    runner = fake_runner({argv: reply})
+    read = github.read_approvers_source(
+        runner, tf, repo=SRC_REPO, branch=SRC_BRANCH, path=SRC_PATH
+    )
+    return read, runner
+
+
+def test_approvers_source_argv_keeps_branch_and_path_out_of_the_query__issue900():
+    argv = github.argv_approvers_source(SRC_REPO, "my-branch", "d/List 1.txt")
+    query = next(a for a in argv if a.startswith("query="))
+    assert "my-branch" not in query and "d/List" not in query
+    assert query == "query=" + github.APPROVERS_QUERY
+    assert "expr=refs/heads/my-branch:d/List 1.txt" in argv
+    assert "ref=refs/heads/my-branch" in argv
+    assert argv[:3] == ["gh", "api", "graphql"]
+    assert "owner=IronbellyOrg" in argv and "name=IronClaude" in argv
+    assert all(argv[i] == "-f" for i in range(3, len(argv), 2))
+
+
+@pytest.mark.parametrize(
+    "kwargs",
+    [
+        {"branch": "refs/heads/x"},
+        {"branch": "a..b"},
+        {"branch": "-x"},
+        {"branch": "a:b"},
+        {"branch": "a b"},
+        {"branch": ""},
+        {"path": "/abs.txt"},
+        {"path": "a/../b.txt"},
+        {"path": "a//b.txt"},
+        {"path": ""},
+        {"path": "a\nb.txt"},
+        {"repo": "not a repo"},
+    ],
+)
+def test_approvers_source_argv_refuses_a_bad_argument__issue900(kwargs):
+    args = {"repo": SRC_REPO, "branch": SRC_BRANCH, "path": SRC_PATH, **kwargs}
+    with pytest.raises(ValueError):
+        github.argv_approvers_source(**args)
+
+
+def test_approvers_source_good_reply_gives_the_bytes_and_the_commit__issue900(
+    fake_runner,
+):
+    read, runner = _src_read(fake_runner, _src_body())
+    assert read.value == github.ApproversBlob(SRC_TEXT.encode(), SRC_COMMIT, SRC_OID)
+    assert (read.reason, read.kind) == (None, "ok")
+    assert len(runner.calls) == 1
+
+
+def test_approvers_source_keeps_the_exact_bytes_of_the_text__issue900(fake_runner):
+    text = "1\r\né\n"
+    read, _ = _src_read(
+        fake_runner, _src_body(text=text, byteSize=len(text.encode("utf-8")))
+    )
+    assert read.value.data == text.encode("utf-8")
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        {
+            "data": {
+                "repository": {"object": None, "ref": {"target": {"oid": "a" * 40}}}
+            }
+        },
+        {"data": {"repository": {"object": {"text": ""}, "ref": None}}},
+        {"data": {"repository": None}},
+    ],
+)
+def test_approvers_source_missing_file_branch_or_repo_is_not_found__issue900(
+    fake_runner, body
+):
+    read, _ = _src_read(fake_runner, body)
+    assert (read.value, read.reason, read.kind) == (
+        None,
+        "approvers_unreadable",
+        "not_found",
+    )
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        _src_body(isTruncated=True),
+        _src_body(isBinary=True),
+        _src_body(isBinary=None),
+        _src_body(text=None),
+        _src_body(byteSize=5),
+        _src_body(byteSize=True),
+        _src_body(oid="short"),
+        {"data": {"repository": {"object": {}, "ref": {"target": {"oid": "a" * 40}}}}},
+        {"data": []},
+        [],
+    ],
+)
+def test_approvers_source_unusable_blob_is_malformed__issue900(fake_runner, body):
+    read, _ = _src_read(fake_runner, body)
+    assert (read.value, read.reason, read.kind) == (
+        None,
+        "approvers_unreadable",
+        "malformed",
+    )
+
+
+@pytest.mark.parametrize("commit", ["A" * 40, "a" * 39, "a" * 41, "g" * 40, "", None])
+def test_approvers_source_commit_not_40_lowercase_hex_is_malformed__issue900(
+    fake_runner, commit
+):
+    body = _src_body()
+    body["data"]["repository"]["ref"] = {"target": {"oid": commit}}
+    read, _ = _src_read(fake_runner, body)
+    assert (read.value, read.kind) == (None, "malformed")
+
+
+def test_approvers_source_errors_key_fails_with_the_role_kind__issue900(fake_runner):
+    plain = {"errors": [{"message": "boom"}], "data": None}
+    rate = {"errors": [{"type": "RATE_LIMITED", "message": "x"}], "data": None}
+    scope = {"errors": [{"type": "INSUFFICIENT_SCOPES"}], "data": None}
+    for body, kind in ((plain, "failed"), (rate, "rate_limited"), (scope, "failed")):
+        read, _ = _src_read(fake_runner, {**_src_body(), **body})
+        assert (read.value, read.reason, read.kind) == (
+            None,
+            "approvers_unreadable",
+            kind,
+        )
+
+
+def test_approvers_source_non_json_reply_fails__issue900(fake_runner):
+    read, _ = _src_read(fake_runner, result(stdout="not json", argv=_src_argv()))
+    assert (read.value, read.kind) == (None, "non_json")
+
+
+@pytest.mark.parametrize(
+    ("reply", "kind"),
+    [
+        (result(timed_out=True), "gh_timeout"),
+        (result(stderr="gh: HTTP 502", returncode=1), "gh_timeout"),
+        (result(stderr="gh: HTTP 401", returncode=1), "auth_failed"),
+        (
+            result(stderr="gh: API rate limit exceeded (HTTP 403)", returncode=1),
+            "rate_limited",
+        ),
+        (result(stderr="needs read:project", returncode=1), "failed"),
+        (result(stderr="boom", returncode=1), "failed"),
+    ],
+)
+def test_approvers_source_failures_map_like_the_role_read__issue900(
+    fake_runner, reply, kind
+):
+    read, _ = _src_read(fake_runner, reply)
+    assert (read.value, read.reason, read.kind) == (None, "approvers_unreadable", kind)
+    role = github._role_result(github._failed(github.classify(reply), "x"))
+    assert read.kind == role.kind
+
+
+def test_approvers_source_no_time_left_makes_no_call__issue900(fake_runner):
+    read, runner = _src_read(fake_runner, _src_body(), tf=lambda: None)
+    assert (read.value, read.kind) == (None, "gh_timeout")
+    assert runner.calls == []
+
+
+def test_approvers_source_is_one_shared_call_and_spends_no_budget__issue900(
+    fake_runner,
+):
+    budget = github.CallBudget()
+
+    def tf() -> float:
+        budget.spend_shared()
+        return 30.0
+
+    read, runner = _src_read(fake_runner, _src_body(), tf=tf)
+    assert read.value is not None
+    assert len(runner.calls) == 1
+    assert (budget.calls, budget.shared_calls) == (0, 1)


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
No existing symbol changed: argv_approvers_source, read_approvers_source, ApproversBlob, APPROVERS_QUERY and APPROVERS_UNREADABLE_REASON are new, so no dependents exist yet (Grep for each name over src and tests finds only this task's files). The existing helpers they reuse (_call, classify, _failed, _role_result, _errors_kind) are unchanged. tests/issue_watch/test_module_boundaries.py pins that github.py imports only runner and predicates.
