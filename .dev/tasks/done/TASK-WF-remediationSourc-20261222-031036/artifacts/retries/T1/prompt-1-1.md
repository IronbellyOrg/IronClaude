9f0116f983d80e60bcdda2e95a0687ea10f6adf6
Review one task for spec compliance.

Task brief: Task id T1 (plan /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/TASK-WF-remediationSourc-20261222-031036.md, "## Task 1"). Title: Add the regression tests and record their failing run against the unmodified gate.

Task text: Edit these test files and nothing else. In `tests/skills/test_plan_gate.py`, after the last existing test (line 675), add tests built with the existing helpers `make_repo`, `write_pkg`, `write_record`, `with_record` and `git`, each setting `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` to `os.devnull` through `monkeypatch.setenv`. The tests are: a different pushurl (set with `git remote set-url --push origin https://github.com/evil/other.git`) while the record names the fetch repository acme/demo lifts nothing (exit 1, no `approved_by_record`, `record.honoured` false, reason names both repositories); a record for the push repository evil/other is honoured; two pushurls naming different repositories are refused, with "origin cannot be read" in the reason; two pushurls in ssh and https form of acme/demo are honoured; a parametrized test that each push URL form (https with and without `.git`, scp-like `git@github.com:acme/demo.git`, `ssh://git@github.com/acme/demo.git`, `ssh://git@github.com:22/acme/demo`, https with credentials) reduces to acme/demo while the fetch URL names another repository; a parametrized test that an unreadable pushurl (`/srv/demo.git`, `file:///srv/demo.git`, `not-a-github-url`) refuses the record; one unreadable pushurl among several refuses the record; an https fetch address with an ssh push address of the same repository is honoured; a pushInsteadOf rewrite to another owner (`git config url.https://github.com/evil/.pushInsteadOf https://github.com/acme/`) lifts nothing; an insteadOf alias is expanded before the identity is read.

In `tests/skills/test_plan_gate_record_schema.py`, which loads the script as `rm`, add a test that monkeypatches `rm._git` and asserts `_origin_repository` asks for exactly the arguments remote, get-url, --push, --all, origin, and a parametrized test over fake output: empty output and blank lines give None, two forms of one repository give acme/demo, two different repositories give None.

In `tests/skills/test_worker_contract.py`, near the existing pins at lines 7398-7409, add a test that the Publish order bullet of `src/superclaude/core/WORKER-CONTRACT.md` contains `get-url --push --all origin`. In `tests/issue_pipeline/test_publish_ok.py`, add a test that `publish-ok --help` (squash whitespace first) names the push destination; read the current help output first so the assertion fails for the right reason.

Acceptance criteria (ids in source order):
- T1.AC1: The new tests exist in the four named test files and each new test that is not a control named in the pass-before bullet below is written to fail for the stated reason before the gate and wording change.
- T1.AC2: Running the new tests against the unmodified gate, for example `uv run pytest tests/skills/test_plan_gate.py tests/skills/test_plan_gate_record_schema.py tests/skills/test_worker_contract.py tests/issue_pipeline/test_publish_ok.py -k "pushurl or push_url or push or publish"`, shows the different-pushurl test failing because the gate exits 0 with `approved_by_record` true; the failing output is saved to ./artifacts/t1-red.log and the log names the failing test ids. (The plan's own review asked for the four test files to be run whole instead of with -k and for the new test ids to be named by the log; the log at ./artifacts/t1-red.log is that whole run, ./artifacts is /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts.)
- T1.AC3: Tests that are expected to pass before and after (for the gate tests, the two pushurls in ssh and https form of acme/demo, an https fetch address with an ssh push address of the same repository, and the insteadOf alias; for the schema tests, empty output, blank lines and two different repositories, which all give None) are marked as such in their docstring.
- T1.AC4: No file other than the four test files and ./artifacts/t1-red.log changes.
- T1.AC5: Start state: none, launch path unchanged: tests/skills/test_plan_gate.py:604

Global constraints: Plan "## Constraints":
- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The git configuration of every new test is isolated: `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are set to `os.devnull`, so a developer's own insteadOf settings cannot change the result.
- The final independent review that `/sc:implement` runs is the off-path review of the pipeline hardening closure: it must consume the whole diff of the branch against origin/integration, including uncommitted work, and check the fail-closed cases (empty output, one unreadable address, addresses naming different repositories). The hardening verdict stays blocked until that review and the red and green logs of Tasks 1 and 2 exist; no step re-greens it.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.

Start sha: 9f0116f983d80e60bcdda2e95a0687ea10f6adf6
Diff against the start snapshot: Working directory /home/coder/workspaces/worktrees/IronClaude/issue-1215. First the tracked changes (`git diff <start tree> -- tests`), then the untracked file of the touched set, ./artifacts/t1-red.log (as a new-file diff). Read the real files too.

diff --git a/tests/issue_pipeline/test_publish_ok.py b/tests/issue_pipeline/test_publish_ok.py
index f8f046f18..fdc2ef8fe 100644
--- a/tests/issue_pipeline/test_publish_ok.py
+++ b/tests/issue_pipeline/test_publish_ok.py
@@ -220,6 +220,14 @@ def test_a_symlinked_store_is_refused(tmp_path: Path) -> None:
     assert result.exit_code == 1 and result.output.strip() == "refused:bad-dir"
 
 
+def test_the_repo_help_names_the_push_destination() -> None:
+    """Issue 1215: the gate binds the row to where a push goes, so the writer help says so."""
+    result = CliRunner().invoke(issue_pipeline_group, ["publish-ok", "--help"])
+    assert result.exit_code == 0
+    help_text = " ".join(result.output.split())
+    assert "the checkout pushes to" in help_text, help_text
+
+
 def test_the_verb_prints_one_closed_word_and_no_issue_text(store: Path) -> None:
     result = _order(store)
     assert result.output == "recorded\n"
diff --git a/tests/skills/test_plan_gate.py b/tests/skills/test_plan_gate.py
index 115c00cc7..adbbd35e2 100644
--- a/tests/skills/test_plan_gate.py
+++ b/tests/skills/test_plan_gate.py
@@ -673,3 +673,159 @@ def test_a_record_for_another_repository_name_is_refused(tmp_path):
     store = write_record(tmp_path, head_of(root), repository="acme/other")
     rc, out, err = with_record(root, store)
     assert rc == 1 and "acme/other" in out["record"]["reason"]
+
+
+# --------------------------------------------------------------------------
+# Issue 1215: the record is bound to where a push goes (every push address of origin),
+# not to the fetch address.
+# --------------------------------------------------------------------------
+@pytest.fixture
+def isolated_git_config(monkeypatch):
+    """The gate runs as a child process, so the isolation must be in this process's environment."""
+    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
+    monkeypatch.setenv("GIT_CONFIG_SYSTEM", os.devnull)
+
+
+def push_checkout(tmp_path, *push_urls, fetch=None):
+    """A checkout with a failed plan package; the first push URL is set, the others are added."""
+    root = make_repo(tmp_path)
+    write_pkg(root, FAILED)
+    if fetch is not None:
+        git(root, "remote", "set-url", "origin", fetch)
+    for i, url in enumerate(push_urls):
+        flags = ("--add",) if i else ()
+        git(root, "remote", "set-url", *flags, "--push", "origin", url)
+    return root
+
+
+def assert_lifts_nothing(res):
+    rc, out, err = res
+    seen = (rc, out["status"], out.get("approved_by_record"), out.get("record"))
+    assert rc == 1 and out["status"] == "refused", seen
+    assert "approved_by_record" not in out, seen
+    assert out["record"]["honoured"] is False
+    reason = out["record"]["reason"]
+    # no raw URL and no credential in a reason
+    assert "://" not in reason and "@" not in reason, reason
+    return reason
+
+
+def assert_honoured(res):
+    rc, out, err = res
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+    assert out["record"]["honoured"] is True
+
+
+def test_a_different_pushurl_lifts_nothing_for_a_record_of_the_fetch_repository(
+    tmp_path, isolated_git_config
+):
+    """The issue's test: fails while the gate reads the fetch address of origin."""
+    root = push_checkout(tmp_path, "https://github.com/evil/other.git")
+    store = write_record(tmp_path, head_of(root))  # repository: acme/demo
+    reason = assert_lifts_nothing(with_record(root, store))
+    assert "acme/demo" in reason and "evil/other" in reason, reason
+
+
+def test_a_record_for_the_push_repository_is_honoured(tmp_path, isolated_git_config):
+    root = push_checkout(tmp_path, "https://github.com/evil/other.git")
+    store = write_record(tmp_path, head_of(root), repository="evil/other")
+    assert_honoured(with_record(root, store))
+
+
+def test_two_pushurls_naming_different_repositories_are_refused(
+    tmp_path, isolated_git_config
+):
+    root = push_checkout(
+        tmp_path,
+        "https://github.com/acme/demo.git",
+        "https://github.com/evil/other.git",
+    )
+    store = write_record(tmp_path, head_of(root))
+    reason = assert_lifts_nothing(with_record(root, store))
+    assert "origin cannot be read" in reason, reason
+
+
+def test_two_pushurls_in_ssh_and_https_form_of_one_repository_are_honoured(
+    tmp_path, isolated_git_config
+):
+    """Control: passes before and after the fix (the fetch address already names acme/demo)."""
+    root = push_checkout(
+        tmp_path,
+        "git@github.com:acme/demo.git",
+        "https://github.com/acme/demo.git",
+    )
+    store = write_record(tmp_path, head_of(root))
+    assert_honoured(with_record(root, store))
+
+
+@pytest.mark.parametrize(
+    "url",
+    [
+        "https://github.com/acme/demo.git",
+        "https://github.com/acme/demo",
+        "git@github.com:acme/demo.git",
+        "ssh://git@github.com/acme/demo.git",
+        "ssh://git@github.com:22/acme/demo",
+        "https://user:secret@github.com/acme/demo.git",
+    ],
+)
+def test_every_push_url_form_reduces_to_the_same_owner_and_repo(
+    tmp_path, isolated_git_config, url
+):
+    """The fetch address names another repository, so only the push address can bind the record."""
+    root = push_checkout(tmp_path, url, fetch="https://github.com/evil/other.git")
+    store = write_record(tmp_path, head_of(root))
+    assert_honoured(with_record(root, store))
+
+
+@pytest.mark.parametrize(
+    "url", ["/srv/demo.git", "file:///srv/demo.git", "not-a-github-url"]
+)
+def test_an_unreadable_pushurl_honours_no_record(tmp_path, isolated_git_config, url):
+    root = push_checkout(tmp_path, url)
+    store = write_record(tmp_path, head_of(root))
+    reason = assert_lifts_nothing(with_record(root, store))
+    assert "origin cannot be read" in reason, reason
+
+
+def test_one_unreadable_pushurl_among_several_honours_no_record(
+    tmp_path, isolated_git_config
+):
+    root = push_checkout(
+        tmp_path, "https://github.com/acme/demo.git", "not-a-github-url"
+    )
+    store = write_record(tmp_path, head_of(root))
+    reason = assert_lifts_nothing(with_record(root, store))
+    assert "origin cannot be read" in reason, reason
+
+
+def test_an_https_fetch_address_with_an_ssh_push_address_of_one_repository_is_honoured(
+    tmp_path, isolated_git_config
+):
+    """Control: passes before and after the fix (both addresses name acme/demo)."""
+    root = push_checkout(tmp_path, "git@github.com:acme/demo.git")
+    store = write_record(tmp_path, head_of(root))
+    assert_honoured(with_record(root, store))
+
+
+def test_a_push_rewrite_to_another_owner_lifts_nothing(tmp_path, isolated_git_config):
+    root = push_checkout(tmp_path)
+    git(
+        root,
+        "config",
+        "url.https://github.com/evil/.pushInsteadOf",
+        "https://github.com/acme/",
+    )
+    store = write_record(tmp_path, head_of(root))
+    reason = assert_lifts_nothing(with_record(root, store))
+    assert "acme/demo" in reason and "evil/demo" in reason, reason
+
+
+def test_an_insteadof_alias_is_expanded_before_the_identity_is_read(
+    tmp_path, isolated_git_config
+):
+    """Control: passes before and after the fix (git expands the alias for both reads)."""
+    root = push_checkout(tmp_path, fetch="gh:acme/demo.git")
+    git(root, "config", "url.https://github.com/.insteadOf", "gh:")
+    store = write_record(tmp_path, head_of(root))
+    assert_honoured(with_record(root, store))
diff --git a/tests/skills/test_plan_gate_record_schema.py b/tests/skills/test_plan_gate_record_schema.py
index 7a809a82f..7eb2a38e5 100644
--- a/tests/skills/test_plan_gate_record_schema.py
+++ b/tests/skills/test_plan_gate_record_schema.py
@@ -201,3 +201,52 @@ def test_a_row_the_cli_reader_rejects_never_lifts_the_refusal(tmp_path, name):
         "reason": "the publish-ok record is malformed",
     }
     assert "E-PLAN-RECORD" in err
+
+
+# --------------------------------------------------------------------------
+# Issue 1215: the identity of origin is read from every push address.
+# --------------------------------------------------------------------------
+def test_the_origin_identity_asks_git_for_every_push_address(monkeypatch):
+    calls = []
+
+    def fake_git(root, *args):
+        calls.append(args)
+        return "https://github.com/acme/demo.git\n"
+
+    monkeypatch.setattr(rm, "_git", fake_git)
+    assert rm._origin_repository("unused") == "acme/demo"
+    assert calls == [("remote", "get-url", "--push", "--all", "origin")]
+
+
+@pytest.mark.parametrize(
+    "output, expected",
+    [
+        # Controls: the same result before and after the change.
+        ("", None),
+        ("\n\n", None),
+        ("https://github.com/acme/demo.git\nhttps://github.com/evil/other.git\n", None),
+        ("https://github.com/acme/demo.git\nnot-a-github-url\n", None),
+        ("\nssh://git@github.com:22/acme/demo\n\n", "acme/demo"),
+        # Fails before the change: only a per-line reduction gives one identity for two lines.
+        (
+            "https://github.com/acme/demo.git\ngit@github.com:acme/demo.git\n",
+            "acme/demo",
+        ),
+    ],
+)
+def test_the_origin_identity_is_one_repository_or_none(monkeypatch, output, expected):
+    """Control for the first five cases (empty output, blank lines, two different repositories,
+    one unreadable line, one address): the same result before and after the change. Only the
+    last case (two forms of one repository) fails before it."""
+    monkeypatch.setattr(rm, "_git", lambda root, *args: output)
+    assert rm._origin_repository("unused") == expected
+
+
+def test_the_origin_identity_is_none_when_git_cannot_run(monkeypatch):
+    """Control: None before and after the change."""
+
+    def failing_git(root, *args):
+        raise rm.RemediateError("E-PLAN-CONTRACT", "git remote failed")
+
+    monkeypatch.setattr(rm, "_git", failing_git)
+    assert rm._origin_repository("unused") is None
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index f54dbf233..5c01b63c1 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -7409,6 +7409,14 @@ def test_1147_the_coordinator_may_write_the_record_only_under_the_grant_row():
     assert "never lifted by a record" in duty
 
 
+def test_1215_the_publish_order_names_the_push_destination_of_origin():
+    duty = (
+        _contract().split("- **Publish order (issue 1147).**", 1)[1].split("\n", 1)[0]
+    )
+    assert "get-url --push --all origin" in duty
+    assert "push destination" in duty
+
+
 def test_1147_every_relayed_order_that_opens_a_pull_request_carries_the_stop_sentence():
     text = _contract()
     duty = text.split("- **Order wording (issue 1147).**", 1)[1].split("\n", 1)[0]
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t1-red.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t1-red.log
new file mode 100644
index 000000000..6d4f096a7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts/t1-red.log
@@ -0,0 +1,193 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1215
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 1721 items
+
+tests/skills/test_plan_gate.py ......................................... [  2%]
+..........................FFF.FFFFFFFFFF.F.                              [  4%]
+tests/skills/test_plan_gate_record_schema.py ........................... [  6%]
+...............F.....F.                                                  [  7%]
+tests/skills/test_worker_contract.py ................................... [  9%]
+........................................................................ [ 14%]
+........................................................................ [ 18%]
+........................................................................ [ 22%]
+........................................................................ [ 26%]
+........................................................................ [ 30%]
+........................................................................ [ 34%]
+........................................................................ [ 39%]
+........................................................................ [ 43%]
+........................................................................ [ 47%]
+........................................................................ [ 51%]
+........................................................................ [ 55%]
+........................................................................ [ 60%]
+........................................................................ [ 64%]
+........................................................................ [ 68%]
+........................................................................ [ 72%]
+........................................................................ [ 76%]
+........................................................................ [ 80%]
+........................................................................ [ 85%]
+........................................................................ [ 89%]
+........................................................................ [ 93%]
+...................F.................................................... [ 97%]
+............                                                             [ 98%]
+tests/issue_pipeline/test_publish_ok.py .........................F..     [100%]
+
+=================================== FAILURES ===================================
+_ test_a_different_pushurl_lifts_nothing_for_a_record_of_the_fetch_repository __
+tests/skills/test_plan_gate.py:725: in test_a_different_pushurl_lifts_nothing_for_a_record_of_the_fetch_repository
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '3e098f6d871c9c67115ce25eda15c47692f2b6ef', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+______________ test_a_record_for_the_push_repository_is_honoured _______________
+tests/skills/test_plan_gate.py:732: in test_a_record_for_the_push_repository_is_honoured
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository evil/other, this checkout's origin is acme/demo
+E     ")
+E   assert (1 == 0)
+_________ test_two_pushurls_naming_different_repositories_are_refused __________
+tests/skills/test_plan_gate.py:744: in test_two_pushurls_naming_different_repositories_are_refused
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '3e098f6d871c9c67115ce25eda15c47692f2b6ef', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://github.com/acme/demo.git] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://github.com/acme/demo] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[git@github.com:acme/demo.git] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[ssh://git@github.com/acme/demo.git] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[ssh://git@github.com:22/acme/demo] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_ test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://user:secret@github.com/acme/demo.git] _
+tests/skills/test_plan_gate.py:778: in test_every_push_url_form_reduces_to_the_same_owner_and_repo
+    assert_honoured(with_record(root, store))
+tests/skills/test_plan_gate.py:715: in assert_honoured
+    assert rc == 0 and out["approved_by_record"] is True, (out, err)
+E   AssertionError: ({'status': 'refused', 'base': 'origin/integration', 'packages': [{'id': 'TASK-WF-demo-20261204-000001', 'state': 'to-...-PLAN-RECORD: not honoured: the publish-ok record is for repository acme/demo, this checkout's origin is evil/other
+E     ")
+E   assert (1 == 0)
+_________ test_an_unreadable_pushurl_honours_no_record[/srv/demo.git] __________
+tests/skills/test_plan_gate.py:787: in test_an_unreadable_pushurl_honours_no_record
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '22d794e307a51dd9e2446ee35a7bf47dfdb6575a', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+______ test_an_unreadable_pushurl_honours_no_record[file:///srv/demo.git] ______
+tests/skills/test_plan_gate.py:787: in test_an_unreadable_pushurl_honours_no_record
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '22d794e307a51dd9e2446ee35a7bf47dfdb6575a', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+________ test_an_unreadable_pushurl_honours_no_record[not-a-github-url] ________
+tests/skills/test_plan_gate.py:787: in test_an_unreadable_pushurl_honours_no_record
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '22d794e307a51dd9e2446ee35a7bf47dfdb6575a', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+_________ test_one_unreadable_pushurl_among_several_honours_no_record __________
+tests/skills/test_plan_gate.py:798: in test_one_unreadable_pushurl_among_several_honours_no_record
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '1fae098665ee9274bc550fe55682b04f213d80f8', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+______________ test_a_push_rewrite_to_another_owner_lifts_nothing ______________
+tests/skills/test_plan_gate.py:820: in test_a_push_rewrite_to_another_owner_lifts_nothing
+    reason = assert_lifts_nothing(with_record(root, store))
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+tests/skills/test_plan_gate.py:704: in assert_lifts_nothing
+    assert rc == 1 and out["status"] == "refused", seen
+E   AssertionError: (0, 'ok', True, {'honoured': True, 'issue': 9, 'head': '1fae098665ee9274bc550fe55682b04f213d80f8', 'packages': ['TASK-WF-demo-20261204-000001']})
+E   assert (0 == 1)
+___________ test_the_origin_identity_asks_git_for_every_push_address ___________
+tests/skills/test_plan_gate_record_schema.py:218: in test_the_origin_identity_asks_git_for_every_push_address
+    assert calls == [("remote", "get-url", "--push", "--all", "origin")]
+E   AssertionError: assert [('remote', '...l', 'origin')] == [('remote', '...l', 'origin')]
+E     
+E     At index 0 diff: ('remote', 'get-url', 'origin') != ('remote', 'get-url', '--push', '--all', 'origin')
+E     Use -v to get more diff
+_ test_the_origin_identity_is_one_repository_or_none[https://github.com/acme/demo.git\ngit@github.com:acme/demo.git\n-acme/demo] _
+tests/skills/test_plan_gate_record_schema.py:239: in test_the_origin_identity_is_one_repository_or_none
+    assert rm._origin_repository("unused") == expected
+E   AssertionError: assert None == 'acme/demo'
+E    +  where None = <function _origin_repository at 0x7c338f9be5c0>('unused')
+E    +    where <function _origin_repository at 0x7c338f9be5c0> = rm._origin_repository
+_______ test_1215_the_publish_order_names_the_push_destination_of_origin _______
+tests/skills/test_worker_contract.py:7416: in test_1215_the_publish_order_names_the_push_destination_of_origin
+    assert "get-url --push --all origin" in duty
+E   assert 'get-url --push --all origin' in " After the owner's own chat order to publish a plan package whose review failed, the coordinator runs `superclaude is...h-level guard refuses the verb for a bound worker by a text pattern that is best effort; the grant row is the control."
+________________ test_the_repo_help_names_the_push_destination _________________
+tests/issue_pipeline/test_publish_ok.py:228: in test_the_repo_help_names_the_push_destination
+    assert "the checkout pushes to" in help_text, help_text
+E   AssertionError: Usage: issue-pipeline publish-ok [OPTIONS] Record the owner's order to publish a failed plan, or end it (coordinator only). Prints one closed word: recorded, revoked, or refused:<reason>. The row binds the order to the repository, HEAD and the package ids; the plan gate honours it only while all three match. Options: --issue INTEGER RANGE [x>=1; required] --head TEXT 40 lowercase hex: the head the worker reported. --package TEXT A refused plan package id (repeat for each). --evidence-id TEXT The owner's chat order id. --actor TEXT Actor id. --repo TEXT owner/repo of the issue's repository (the checkout's origin); the gate honours the row only there. --revoke End the issue's row; give no other option. --store PATH The launch-level store; default ~/.claude/state/launch- level. --help Show this message and exit.
+E   assert 'the checkout pushes to' in "Usage: issue-pipeline publish-ok [OPTIONS] Record the owner's order to publish a failed plan, or end it (coordinator ...option. --store PATH The launch-level store; default ~/.claude/state/launch- level. --help Show this message and exit."
+=========================== short test summary info ============================
+FAILED tests/skills/test_plan_gate.py::test_a_different_pushurl_lifts_nothing_for_a_record_of_the_fetch_repository
+FAILED tests/skills/test_plan_gate.py::test_a_record_for_the_push_repository_is_honoured
+FAILED tests/skills/test_plan_gate.py::test_two_pushurls_naming_different_repositories_are_refused
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://github.com/acme/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://github.com/acme/demo]
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[git@github.com:acme/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[ssh://git@github.com/acme/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[ssh://git@github.com:22/acme/demo]
+FAILED tests/skills/test_plan_gate.py::test_every_push_url_form_reduces_to_the_same_owner_and_repo[https://user:secret@github.com/acme/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_an_unreadable_pushurl_honours_no_record[/srv/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_an_unreadable_pushurl_honours_no_record[file:///srv/demo.git]
+FAILED tests/skills/test_plan_gate.py::test_an_unreadable_pushurl_honours_no_record[not-a-github-url]
+FAILED tests/skills/test_plan_gate.py::test_one_unreadable_pushurl_among_several_honours_no_record
+FAILED tests/skills/test_plan_gate.py::test_a_push_rewrite_to_another_owner_lifts_nothing
+FAILED tests/skills/test_plan_gate_record_schema.py::test_the_origin_identity_asks_git_for_every_push_address
+FAILED tests/skills/test_plan_gate_record_schema.py::test_the_origin_identity_is_one_repository_or_none[https://github.com/acme/demo.git\ngit@github.com:acme/demo.git\n-acme/demo]
+FAILED tests/skills/test_worker_contract.py::test_1215_the_publish_order_names_the_push_destination_of_origin
+FAILED tests/issue_pipeline/test_publish_ok.py::test_the_repo_help_names_the_push_destination
+======================= 18 failed, 1703 passed in 20.65s =======================
+rc=1

Codegraph context: index_state: fresh; checked_at: 2026-12-22T03:16:41Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1215; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1215. Standing line: call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (this task changes tests only; no product symbol definition, signature or behaviour changed).

Delta diff from the previous reviewed tree (empty on the first review): (empty, first review)
Earlier blocking findings of this start (empty on the first review): (empty, first review)
Saved-probe re-check hit locations (may be empty): (none)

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
