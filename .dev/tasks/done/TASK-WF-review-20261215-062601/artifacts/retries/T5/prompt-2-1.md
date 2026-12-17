3d2826d46f4fcecac0f251c4833531824e676048
Review one task for spec compliance.

Task brief: ## Task 5: Add the lineage subcommand (default branch, fetch, ancestry)

Depends on: Task 4

Add `lineage <version> [--refresh]` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` and its cases to `tests/skills/test_post_release_resolve.py`. It resolves the default branch live with `git ls-remote --symref origin HEAD` (the `ref: refs/heads/<name>` line), falling back to `git symbolic-ref refs/remotes/origin/HEAD` only when the remote cannot be reached, and prints the value with `source=live` or `source=fallback`. It fetches only `git fetch origin '+refs/heads/<name>:refs/remotes/origin/<name>'`, adding the single non-forced refspec `refs/tags/<version>:refs/tags/<version>` only when the tag is not local (so a fetch never moves or deletes a tag, and there is no `--tags`). A fetch failure prints `fetch=failed` with the first line of git's error (spaces replaced by `_`) and never becomes a plain "unverified". It then checks the tag is local, and runs `git merge-base --is-ancestor <version>^{commit} refs/remotes/origin/<name>`. The line is `RESOLVE lineage PASSED|FAILED|UNVERIFIED ...` with `default_branch`, `source`, `fetch`, `tag_commit`, `reason` (`fetch-failed`, `fallback-default-branch`, `tag-not-local`, `ancestry-check-failed`). `PASSED` needs a live default branch, a successful fetch and exit 0 from the ancestry check; a fallback value or a failed fetch can only give `UNVERIFIED`. On `FAILED`, or with `--refresh`, it also runs `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'` (no `--tags`) and lists `git branch -r --contains <version>` without the `origin/HEAD ->` alias, at most 10 (`contains=a,b`, `truncated=yes|no`, `refresh=ok|failed`).

Acceptance criteria:
- Tests (failing first) cover: the default branch left out of the clone's `remote.origin.fetch` still gives `PASSED`; a broken origin URL after a local tag exists gives `UNVERIFIED` with `fetch=failed`; a tag not on the default branch gives `FAILED` with a `contains` list or "none"; a name-different default branch is read live (fixture default branch `prod`); the fallback path gives `UNVERIFIED`; a local tag that the origin lacks is still present after a `FAILED` run (the prune refresh never deletes local tags); a diverged local tag makes `lineage` stop with the `tag` word, never a silent fetch failure.
- `lineage` on a version whose local and origin tags differ prints the `TAG_DIFFERS` word and does not fetch (so the "would clobber existing tag" failure never appears as a fetch error); Task 8 pins in the skill that `tag` runs first.

AC ids: T5.AC1, T5.AC2
T5.AC1 = Tests (failing first) cover: the default branch left out of the clone's `remote.origin.fetch` still gives `PASSED`; a broken origin URL after a local tag exists gives `UNVERIFIED` with `fetch=failed`; a tag not on the default branch gives `FAILED` with a `contains` list or "none"; a name-different default branch is read live (fixture default branch `prod`); the fallback path gives `UNVERIFIED`; a local tag that the origin lacks is still present after a `FAILED` run (the prune refresh never deletes local tags); a diverged local tag makes `lineage` stop with the `tag` word, never a silent fetch failure.
T5.AC2 = `lineage` on a version whose local and origin tags differ prints the `TAG_DIFFERS` word and does not fetch (so the "would clobber existing tag" failure never appears as a fetch error); Task 8 pins in the skill that `tag` runs first.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 3d2826d46f4fcecac0f251c4833531824e676048
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index b8f204cef..3f5dbc7d9 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -6,6 +6,11 @@ any decided outcome (2 for a usage error). The run reads the word and acts on it
 re-derives by hand what this script decided.
 
   tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
+  lineage <version> [--refresh]
+                       default branch (read live), fetch, and is the tag on that branch?
+
+Writes: `tag` writes nothing. `lineage` writes only remote-tracking refs and, when the tag is not
+local yet, that one tag (fetched without force, so a tag is never moved or deleted).
 
 Git is always called with an argument list, never through a shell, and with prompts off.
 """
@@ -125,7 +130,128 @@ def cmd_tag(args):
     emit("tag", word, **fields)
 
 
-COMMANDS = {"tag": cmd_tag}
+# --- lineage -----------------------------------------------------------------------------------
+
+# Tag words after which the run stops: lineage reports them and does nothing else (no fetch).
+_STOP_WORDS = {
+    "TAG_BAD_NAME",
+    "TAG_MISSING",
+    "TAG_LOCAL_ONLY",
+    "TAG_UNREACHABLE",
+    "TAG_DIFFERS",
+}
+MAX_BRANCHES = 10
+
+
+def _default_branch():
+    """(name, source): read live from origin, else the possibly stale local pointer."""
+    code, out, _ = git("ls-remote", "--symref", "origin", "HEAD")
+    if code == 0:
+        for line in out.splitlines():
+            if line.startswith("ref: refs/heads/"):
+                return line[len("ref: refs/heads/") :].split("\t")[0], "live"
+    code, out, _ = git("symbolic-ref", "--quiet", "refs/remotes/origin/HEAD")
+    prefix = "refs/remotes/origin/"
+    if code == 0 and out.strip().startswith(prefix):
+        return out.strip()[len(prefix) :], "fallback"
+    return None, "none"
+
+
+def _first_line(text):
+    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
+    return lines[0] if lines else "-"
+
+
+def _branches_containing(commit):
+    code, out, _ = git("branch", "-r", "--contains", commit)
+    names = []
+    if code == 0:
+        names = [ln.strip() for ln in out.splitlines() if ln.strip() and "->" not in ln]
+    return names
+
+
+def cmd_lineage(args):
+    refresh = "--refresh" in args
+    rest = [a for a in args if a != "--refresh"]
+    if len(rest) != 1:
+        usage("lineage <version> [--refresh]")
+    version = rest[0]
+    word, fields = tag_state(version)
+    if word in _STOP_WORDS:
+        emit("lineage", word, **fields)
+        return
+    ref = f"refs/tags/{version}"
+    branch, source = _default_branch()
+    fetch_ok, fetch_error = True, "-"
+    if branch:
+        code, _, err = git(
+            "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}"
+        )
+        if code != 0:
+            fetch_ok, fetch_error = False, _first_line(err)
+    else:
+        fetch_ok = False
+    if word == "TAG_ORIGIN_ONLY":
+        # One tag, no force: a fetch never moves or deletes a tag (and there is no --tags).
+        code, _, err = git("fetch", "origin", f"{ref}:{ref}")
+        if code != 0:
+            fetch_ok, fetch_error = False, _first_line(err)
+    tag_commit = _local_commit(ref)
+    if not tag_commit:
+        # The tag is still not local after the fetch: the run stops on this reason.
+        emit(
+            "lineage",
+            "UNVERIFIED",
+            default_branch=branch or "-",
+            source=source,
+            fetch="ok" if fetch_ok else "failed",
+            tag_commit="-",
+            fetch_error=fetch_error,
+            reason="tag-not-local",
+        )
+        return
+    reason = None
+    if not branch:
+        reason = "no-default-branch"
+    elif not fetch_ok:
+        reason = "fetch-failed"
+    elif source != "live":
+        reason = "fallback-default-branch"
+    code = 128
+    if branch:
+        code, _, _ = git(
+            "merge-base", "--is-ancestor", tag_commit, f"refs/remotes/origin/{branch}"
+        )
+    out = {
+        "default_branch": branch or "-",
+        "source": source,
+        "fetch": "ok" if fetch_ok else "failed",
+        "tag_commit": tag_commit,
+    }
+    if not fetch_ok:
+        out["fetch_error"] = fetch_error
+    if reason is None and code == 0:
+        result = "PASSED"
+    elif reason is None and code == 1:
+        result = "FAILED"
+    else:
+        result = "UNVERIFIED"
+        out["reason"] = reason or "ancestry-check-failed"
+    if result == "FAILED" or refresh:
+        # The first fetch got only the default branch. Refresh every remote branch (explicit
+        # mapping, so a single-branch clone is covered; --prune drops tracking refs of branches
+        # deleted on origin; no --tags, because with --prune that would delete local tags).
+        code, _, _ = git(
+            "fetch", "origin", "--prune", "+refs/heads/*:refs/remotes/origin/*"
+        )
+        names = _branches_containing(tag_commit)
+        out["refresh"] = "ok" if code == 0 else "failed"
+        out["contains"] = ",".join(names[:MAX_BRANCHES]) or "none"
+        out["truncated"] = "yes" if len(names) > MAX_BRANCHES else "no"
+    emit("lineage", result, **out)
+
+
+COMMANDS = {"tag": cmd_tag, "lineage": cmd_lineage}
 
 
 def entry(argv):
diff --git a/tests/skills/test_post_release_resolve.py b/tests/skills/test_post_release_resolve.py
index 1cc6315f0..6202e3dfb 100644
--- a/tests/skills/test_post_release_resolve.py
+++ b/tests/skills/test_post_release_resolve.py
@@ -5,11 +5,13 @@ that pushes to it and a `work` clone the script runs in (tests/skills/post_relea
 No network is used. The tests that came first in the history failed with "script not found".
 """
 
+import importlib.util
 import re
 
 import pytest
 
 from tests.skills.post_release_fixtures import (
+    DEFAULT_BRANCH,
     SCRIPT,
     git,
     make_repos,
@@ -59,6 +61,20 @@ def test_same_name_at_different_commits_is_tag_differs(tmp_path, annotated):
     assert other != origin_commit
 
 
+@pytest.mark.parametrize("origin_annotated", [True, False])
+def test_mixed_tag_kinds_at_different_commits_is_tag_differs(
+    tmp_path, origin_annotated
+):
+    # An annotated tag on one side and a lightweight tag on the other: still two commits.
+    repos = make_repos(tmp_path)
+    origin_commit = repos.tag_seed("v1.0", annotated=origin_annotated)
+    other = repos.commit(repos.work, "local-only.txt")
+    repos.tag_work("v1.0", other, annotated=not origin_annotated)
+    word, fields = _tag(repos, "v1.0")
+    assert word == "TAG_DIFFERS"
+    assert (fields["local_commit"], fields["origin_commit"]) == (other, origin_commit)
+
+
 def test_local_tag_only_is_reported_as_local_only(tmp_path):
     repos = make_repos(tmp_path)
     repos.tag_work("v2.0.0", repos.commit(repos.work, "b.txt"))
@@ -165,6 +181,187 @@ def test_tag_subcommand_leaves_every_ref_and_tag_alone(tmp_path, scenario):
     assert git(repos.work, "status", "--porcelain") == status_before
 
 
+# --- lineage: default branch, fetch and ancestry (M4, M1) ---------------------------------------
+
+
+def _lineage(repos, version, *extra):
+    sub, word, fields, code = run_resolve(repos.work, "lineage", version, *extra)
+    assert sub == "lineage" and code == 0
+    return word, fields
+
+
+def _side_branch_tag(repos, name="v1.0", branch="rel/x"):
+    """A tag on a commit that only the side branch holds, pushed to origin."""
+    git(repos.seed, "checkout", "-q", "-b", branch)
+    repos.commit(repos.seed, "side.txt")
+    git(repos.seed, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")
+    commit = repos.tag_seed(name)
+    git(repos.seed, "checkout", "-q", DEFAULT_BRANCH)
+    return commit
+
+
+def test_default_branch_left_out_of_the_fetch_settings_still_passes(tmp_path):
+    repos = make_repos(tmp_path)
+    # A single-branch style clone: the default branch is not in remote.origin.fetch and its
+    # tracking ref is gone.
+    git(
+        repos.work,
+        "config",
+        "remote.origin.fetch",
+        "+refs/heads/other:refs/remotes/origin/other",
+    )
+    git(repos.work, "update-ref", "-d", f"refs/remotes/origin/{DEFAULT_BRANCH}")
+    commit = repos.tag_seed("v1.0")
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "PASSED"
+    assert fields["default_branch"] == DEFAULT_BRANCH  # read live, never guessed
+    assert fields["source"] == "live" and fields["fetch"] == "ok"
+    assert fields["tag_commit"] == commit
+    # The origin-only tag was brought in, and the tracking ref now exists.
+    assert git(repos.work, "rev-parse", "refs/tags/v1.0^{commit}") == commit
+    git(repos.work, "rev-parse", "--verify", f"refs/remotes/origin/{DEFAULT_BRANCH}")
+
+
+def test_a_failed_fetch_is_shown_and_is_never_a_pass(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_work("v1.0", repos.tag_seed("v1.0"))
+    repos.break_origin()
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "UNVERIFIED"
+    assert fields["fetch"] == "failed"
+    assert fields["reason"] == "fetch-failed"
+    assert (
+        fields["fetch_error"] != "-"
+    )  # the cause is shown, not folded into "unverified"
+
+
+def test_a_tag_off_the_default_branch_fails_and_names_the_branches_that_hold_it(
+    tmp_path,
+):
+    repos = make_repos(tmp_path)
+    commit = _side_branch_tag(repos)
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "FAILED"
+    assert fields["tag_commit"] == commit
+    assert fields["contains"].split(",") == ["origin/rel/x"]
+    assert fields["refresh"] == "ok" and fields["truncated"] == "no"
+
+
+def test_a_tag_no_remote_branch_holds_says_so(tmp_path):
+    repos = make_repos(tmp_path)
+    git(repos.seed, "checkout", "-q", "--detach")
+    repos.commit(repos.seed, "loose.txt")
+    repos.tag_seed("v1.0")
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "FAILED"
+    assert fields["contains"] == "none"
+
+
+def test_a_dangling_origin_head_falls_back_and_is_never_a_pass(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_work("v1.0", repos.tag_seed("v1.0"))
+    git(repos.origin, "symbolic-ref", "HEAD", "refs/heads/gone")
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "UNVERIFIED"
+    assert fields["source"] == "fallback"
+    assert fields["reason"] == "fallback-default-branch"
+    assert fields["default_branch"] == DEFAULT_BRANCH
+
+
+def test_a_diverged_local_tag_stops_before_any_fetch(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_seed("v1.0")
+    repos.tag_work("v1.0", repos.commit(repos.work, "local.txt"))
+    repos.commit(repos.seed, "newer.txt")
+    repos.push_seed()  # origin has moved; a fetch would change the tracking ref
+    before = snapshot(repos.work)
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "TAG_DIFFERS"  # the tag word, not a fetch error
+    assert fields["local_commit"] != fields["origin_commit"]
+    assert snapshot(repos.work) == before
+
+
+def test_the_pruning_refresh_never_deletes_a_local_tag_the_remote_lacks(tmp_path):
+    repos = make_repos(tmp_path)
+    git(repos.seed, "push", "-q", "origin", "HEAD:refs/heads/old")
+    git(repos.work, "fetch", "-q", "origin")
+    git(repos.work, "rev-parse", "--verify", "refs/remotes/origin/old")
+    git(repos.seed, "push", "-q", "origin", ":refs/heads/old")
+    repos.tag_work("v0.9", git(repos.work, "rev-parse", "HEAD"))
+    _side_branch_tag(repos)
+    word, fields = _lineage(repos, "v1.0")
+    assert word == "FAILED" and fields["refresh"] == "ok"
+    assert "v0.9" in git(repos.work, "tag", "--list").split()  # local tag kept
+    # The refresh did prune the tracking ref of the branch deleted on origin.
+    assert (
+        git(
+            repos.work,
+            "rev-parse",
+            "--verify",
+            "--quiet",
+            "refs/remotes/origin/old",
+            check=False,
+        )
+        == ""
+    )
+
+
+def test_refresh_flag_lists_the_branches_even_when_the_check_passes(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_seed("v1.0")
+    word, fields = _lineage(repos, "v1.0", "--refresh")
+    assert word == "PASSED"
+    assert f"origin/{DEFAULT_BRANCH}" in fields["contains"].split(",")
+
+
+@pytest.mark.parametrize("word_in", ["TAG_MISSING", "TAG_LOCAL_ONLY", "TAG_BAD_NAME"])
+def test_lineage_passes_the_stop_words_of_the_tag_check_through(tmp_path, word_in):
+    repos = make_repos(tmp_path)
+    version = {
+        "TAG_MISSING": "v7.7.7",
+        "TAG_LOCAL_ONLY": "v8.8.8",
+        "TAG_BAD_NAME": "v*",
+    }[word_in]
+    if word_in == "TAG_LOCAL_ONLY":
+        repos.tag_work(version, repos.commit(repos.work, "z.txt"))
+    word, _fields = _lineage(repos, version)
+    assert word == word_in
+
+
+def test_a_tag_that_is_not_local_after_the_fetch_stops_the_run(
+    tmp_path, monkeypatch, capsys
+):
+    # The fetch of the one missing tag fails; the run must not go on with no tag to anchor to.
+    # The tagged commit is on no branch, so the fetch of the default branch cannot bring the
+    # tag in by git's tag auto-following.
+    repos = make_repos(tmp_path)
+    git(repos.seed, "checkout", "-q", "--detach")
+    repos.commit(repos.seed, "loose.txt")
+    repos.tag_seed("v3.0.0")
+    spec = importlib.util.spec_from_file_location("resolve_under_test", SCRIPT)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    real = module.git
+
+    def fake(*args, cwd=None):
+        if (
+            args
+            and args[0] == "fetch"
+            and any(a.startswith("refs/tags/") for a in args)
+        ):
+            return 1, "", "fatal: boom"
+        return real(*args, cwd=cwd)
+
+    monkeypatch.setattr(module, "git", fake)
+    monkeypatch.chdir(repos.work)
+    module.entry(["resolve.py", "lineage", "v3.0.0"])
+    line = capsys.readouterr().out.strip()
+    # The result words stay PASSED, FAILED and UNVERIFIED; the reason is what the run stops on.
+    assert line.startswith("RESOLVE lineage UNVERIFIED ")
+    assert "reason=tag-not-local" in line.split()
+    assert "fetch_error=fatal:_boom" in line.split()
+
+
 # --- shape of the script itself ----------------------------------------------------------------
 
 

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index dd5090fc0..3f5dbc7d9 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -198,7 +198,17 @@ def cmd_lineage(args):
             fetch_ok, fetch_error = False, _first_line(err)
     tag_commit = _local_commit(ref)
     if not tag_commit:
-        emit("lineage", "TAG_NOT_LOCAL", version=version, fetch_error=fetch_error)
+        # The tag is still not local after the fetch: the run stops on this reason.
+        emit(
+            "lineage",
+            "UNVERIFIED",
+            default_branch=branch or "-",
+            source=source,
+            fetch="ok" if fetch_ok else "failed",
+            tag_commit="-",
+            fetch_error=fetch_error,
+            reason="tag-not-local",
+        )
         return
     reason = None
     if not branch:
diff --git a/tests/skills/test_post_release_resolve.py b/tests/skills/test_post_release_resolve.py
index cb2c7a917..6202e3dfb 100644
--- a/tests/skills/test_post_release_resolve.py
+++ b/tests/skills/test_post_release_resolve.py
@@ -356,7 +356,10 @@ def test_a_tag_that_is_not_local_after_the_fetch_stops_the_run(
     monkeypatch.chdir(repos.work)
     module.entry(["resolve.py", "lineage", "v3.0.0"])
     line = capsys.readouterr().out.strip()
-    assert line.startswith("RESOLVE lineage TAG_NOT_LOCAL ")
+    # The result words stay PASSED, FAILED and UNVERIFIED; the reason is what the run stops on.
+    assert line.startswith("RESOLVE lineage UNVERIFIED ")
+    assert "reason=tag-not-local" in line.split()
+    assert "fetch_error=fatal:_boom" in line.split()
 
 
 # --- shape of the script itself ----------------------------------------------------------------

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:201 anchor="The line is `RESOLVE lineage PASSED|FAILED|UNVERIFIED ...` with `default_branch`, `source`, `fetch`, `tag_commit`, `reason` (`fetch-failed`, `fallback-default-branch`, `tag-not-local`, `ancestry-check-failed`)" chk=n,n,n,y family=lineage-output-contract fix=emit UNVERIFIED with reason=tag-not-local and fetch=failed instead of a new TAG_NOT_LOCAL word; update the test covers="reason (`fetch-failed`, `fallback-default-branch`, `tag-not-local`, `ancestry-check-failed`)" first=A1 origin=new: the code prints RESOLVE lineage TAG_NOT_LOCAL, a word outside the task's closed result set, and never produces the reason tag-not-local the task lists
Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:210:            reason="tag-not-local",
tests/skills/test_post_release_resolve.py:361:    assert "reason=tag-not-local" in line.split()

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
