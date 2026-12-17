85dc0a681dfde470c611aa1de59e8f648f5a0f9b
Review one task for spec compliance.

Task brief: ## Task 4: Create the resolver script with the tag lookup and its behaviour tests

Create `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` (Python standard library only; every git call uses an argument list and never a shell) with the subcommand `tag <version>`, and the fixture module `tests/skills/post_release_fixtures.py` (a local bare `origin`, a clone, annotated and lightweight tags, a way to break the origin URL) copying the approach of `tests/skills/test_release_protocol.py:286-288`. Create `tests/skills/test_post_release_resolve.py`. The subcommand prints exactly one line, `RESOLVE tag <WORD> key=value ...`, and exits 0 for every decided outcome (2 for a usage error). It matches by exact name: `git check-ref-format refs/tags/<version>`, the local lookup `git rev-parse --verify --quiet refs/tags/<version>^{commit}`, and `git ls-remote --tags origin refs/tags/<version> refs/tags/<version>^{}` where only a printed ref equal to `refs/tags/<version>` or `refs/tags/<version>^{}` counts and the peeled line gives the commit. The words are `TAG_OK` (local and origin name the same commit), `TAG_ORIGIN_ONLY`, `TAG_LOCAL_ONLY`, `TAG_DIFFERS` (both exist at different commits; keys `local_commit` and `origin_commit`), `TAG_MISSING` (key `similar` lists up to 10 longer names that start with the version), `TAG_UNREACHABLE` (origin did not answer and the tag is not local), `TAG_LOCAL_UNVERIFIED` (local tag, origin did not answer) and `TAG_BAD_NAME`. The script never writes a ref, a tag or a file.

Acceptance criteria:
- Tests, written first and failing while the script is absent, cover: annotated and lightweight tags with the same name at different commits give `TAG_DIFFERS`; an annotated tag and a lightweight tag at the same commit give `TAG_OK`; only `v1.4.10` existing for `v1.4.1` gives `TAG_MISSING` with `similar` naming it; a name with a glob character gives `TAG_BAD_NAME`; local-only, origin-only, an unreachable origin with and without a local tag.
- A test snapshots `git for-each-ref` and the tag list before and after every subcommand run and asserts they are identical.
- The script source names no branch literal (`main`, `master`, `integration`) and builds no shell string.

AC ids: T4.AC1, T4.AC2, T4.AC3
T4.AC1 = Tests, written first and failing while the script is absent, cover: annotated and lightweight tags with the same name at different commits give `TAG_DIFFERS`; an annotated tag and a lightweight tag at the same commit give `TAG_OK`; only `v1.4.10` existing for `v1.4.1` gives `TAG_MISSING` with `similar` naming it; a name with a glob character gives `TAG_BAD_NAME`; local-only, origin-only, an unreachable origin with and without a local tag.
T4.AC2 = A test snapshots `git for-each-ref` and the tag list before and after every subcommand run and asserts they are identical.
T4.AC3 = The script source names no branch literal (`main`, `master`, `integration`) and builds no shell string.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 85dc0a681dfde470c611aa1de59e8f648f5a0f9b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
new file mode 100755
index 000000000..b8f204cef
--- /dev/null
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -0,0 +1,138 @@
+#!/usr/bin/env python3
+"""Git and manifest helper of the sc-post-release-protocol skill (Python standard library only).
+
+Every call prints exactly one line, `RESOLVE <subcommand> <WORD> key=value ...`, and exits 0 for
+any decided outcome (2 for a usage error). The run reads the word and acts on it; it never
+re-derives by hand what this script decided.
+
+  tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
+
+Git is always called with an argument list, never through a shell, and with prompts off.
+"""
+
+import os
+import subprocess
+import sys
+
+MAX_SIMILAR = 10
+
+
+def git(*args, cwd=None):
+    """Run git; returns (exit code, stdout, stderr). Never raises on a non-zero exit."""
+    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
+    result = subprocess.run(
+        ["git", *args], cwd=cwd, env=env, text=True, capture_output=True
+    )
+    return result.returncode, result.stdout, result.stderr
+
+
+def emit(subcommand, word, **fields):
+    parts = ["RESOLVE", subcommand, word]
+    for key, value in fields.items():
+        text = str(value).strip().replace(" ", "_").replace("\n", "_") or "-"
+        parts.append(f"{key}={text}")
+    print(" ".join(parts))
+
+
+def usage(message):
+    print(f"usage error: {message}", file=sys.stderr)
+    sys.exit(2)
+
+
+# --- tag ---------------------------------------------------------------------------------------
+
+
+def _local_commit(ref):
+    """The commit a local tag points at (a tag object is peeled), or None."""
+    code, out, _ = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
+    return out.strip() if code == 0 and out.strip() else None
+
+
+def _origin_lookup(ref):
+    """('unreachable', None) | ('answered', commit or None).
+
+    `ls-remote` matches by the tail of a ref name, so a branch named `refs/tags/<version>` or any
+    other ref that merely ENDS with the tag name is printed too. Only a printed ref that is exactly
+    `<ref>` (the tag) or `<ref>^{}` (its peeled commit, printed for an annotated tag) counts.
+    """
+    code, out, _ = git("ls-remote", "--tags", "origin", ref, f"{ref}^{{}}")
+    if code != 0:
+        return "unreachable", None
+    plain = peeled = None
+    for line in out.splitlines():
+        sha, _, name = line.partition("\t")
+        if name == ref:
+            plain = sha
+        elif name == f"{ref}^{{}}":
+            peeled = sha
+    # An annotated tag prints the tag object and, peeled, its commit; a lightweight tag prints
+    # the commit itself.
+    return "answered", peeled or plain
+
+
+def _similar(version):
+    """Longer names that merely start with <version> (never the tag itself), local and origin."""
+    names = set()
+    code, out, _ = git(
+        "for-each-ref", "--format=%(refname:strip=2)", f"refs/tags/{version}*"
+    )
+    if code == 0:
+        names.update(out.split())
+    code, out, _ = git("ls-remote", "--tags", "origin", f"refs/tags/{version}*")
+    if code == 0:
+        for line in out.splitlines():
+            name = line.partition("\t")[2]
+            if name.endswith("^{}"):
+                name = name[:-3]
+            if name.startswith(f"refs/tags/{version}"):
+                names.add(name[len("refs/tags/") :])
+    names.discard(version)
+    return sorted(names)[:MAX_SIMILAR]
+
+
+def tag_state(version):
+    """(word, fields) for the exact tag name; shared by `tag` and `lineage`."""
+    ref = f"refs/tags/{version}"
+    if not version or git("check-ref-format", ref)[0] != 0:
+        return "TAG_BAD_NAME", {"version": version or "-"}
+    local = _local_commit(ref)
+    state, origin = _origin_lookup(ref)
+    fields = {
+        "version": version,
+        "local_commit": local or "-",
+        "origin_commit": "unreachable" if state == "unreachable" else (origin or "-"),
+    }
+    if local and origin:
+        word = "TAG_OK" if local == origin else "TAG_DIFFERS"
+    elif local:
+        word = "TAG_LOCAL_UNVERIFIED" if state == "unreachable" else "TAG_LOCAL_ONLY"
+    elif origin:
+        word = "TAG_ORIGIN_ONLY"
+    elif state == "unreachable":
+        word = "TAG_UNREACHABLE"
+    else:
+        word = "TAG_MISSING"
+        similar = _similar(version)
+        if similar:
+            fields["similar"] = ",".join(similar)
+    return word, fields
+
+
+def cmd_tag(args):
+    if len(args) != 1:
+        usage("tag <version>")
+    word, fields = tag_state(args[0])
+    emit("tag", word, **fields)
+
+
+COMMANDS = {"tag": cmd_tag}
+
+
+def entry(argv):
+    if len(argv) < 2 or argv[1] not in COMMANDS:
+        usage(f"one of: {', '.join(COMMANDS)}")
+    COMMANDS[argv[1]](argv[2:])
+
+
+if __name__ == "__main__":
+    entry(sys.argv)
diff --git a/tests/skills/post_release_fixtures.py b/tests/skills/post_release_fixtures.py
new file mode 100644
index 000000000..1b3549526
--- /dev/null
+++ b/tests/skills/post_release_fixtures.py
@@ -0,0 +1,132 @@
+"""Real git repositories for the /sc:post-release resolver tests (issue 1386).
+
+A bare `origin`, a seed clone that pushes to it, and a `work` clone that the resolver runs in. No
+network and no GitHub: `origin` is a local path. The default branch is `prod`, not a name the
+skill or the resolver could guess. Git runs with no global or system configuration.
+"""
+
+import os
+import subprocess
+import sys
+from dataclasses import dataclass
+from pathlib import Path
+
+SCRIPT = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-post-release-protocol"
+    / "scripts"
+    / "resolve.py"
+)
+TEMPLATES = SCRIPT.parent.parent / "templates"
+
+DEFAULT_BRANCH = "prod"
+
+_GIT_ENV = {
+    "GIT_CONFIG_GLOBAL": os.devnull,
+    "GIT_CONFIG_SYSTEM": os.devnull,
+    "GIT_TERMINAL_PROMPT": "0",
+    "GIT_AUTHOR_NAME": "Fixture",
+    "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
+    "GIT_COMMITTER_NAME": "Fixture",
+    "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
+}
+
+
+def env() -> dict:
+    return {**os.environ, **_GIT_ENV}
+
+
+def git(cwd: Path, *args: str, check: bool = True) -> str:
+    result = subprocess.run(
+        ["git", *args], cwd=cwd, env=env(), text=True, capture_output=True
+    )
+    if check and result.returncode != 0:
+        raise AssertionError(f"git {args} failed in {cwd}: {result.stderr}")
+    return result.stdout.strip()
+
+
+@dataclass
+class Repos:
+    root: Path
+    origin: Path
+    seed: Path
+    work: Path
+
+    def commit(self, repo: Path, name: str, text: str = "x\n") -> str:
+        (repo / name).write_text(text, encoding="utf-8")
+        git(repo, "add", name)
+        git(repo, "commit", "-q", "-m", f"add {name}")
+        return git(repo, "rev-parse", "HEAD")
+
+    def push_seed(self) -> None:
+        git(self.seed, "push", "-q", "origin", f"HEAD:refs/heads/{DEFAULT_BRANCH}")
+
+    def sync_work(self) -> None:
+        git(self.work, "fetch", "-q", "origin")
+        git(self.work, "reset", "-q", "--hard", f"origin/{DEFAULT_BRANCH}")
+
+    def tag_seed(self, name: str, annotated: bool = True) -> str:
+        """Tag the seed's HEAD and push the tag; returns the commit."""
+        if annotated:
+            git(self.seed, "tag", "-a", name, "-m", f"release {name}")
+        else:
+            git(self.seed, "tag", name)
+        git(self.seed, "push", "-q", "origin", f"refs/tags/{name}")
+        return git(self.seed, "rev-parse", "HEAD")
+
+    def tag_work(self, name: str, commit: str, annotated: bool = True) -> None:
+        """Make a LOCAL tag in the work clone only."""
+        if annotated:
+            git(self.work, "tag", "-a", name, commit, "-m", f"local {name}")
+        else:
+            git(self.work, "tag", name, commit)
+
+    def break_origin(self) -> None:
+        """Point the work clone's origin at a path that does not exist."""
+        git(self.work, "remote", "set-url", "origin", str(self.root / "gone.git"))
+
+
+def make_repos(tmp_path: Path) -> Repos:
+    """origin (bare) <- seed (pushes) ; work (clone of origin, where the resolver runs)."""
+    origin = tmp_path / "origin.git"
+    seed = tmp_path / "seed"
+    work = tmp_path / "work"
+    git(tmp_path, "init", "-q", "--bare", "-b", DEFAULT_BRANCH, str(origin))
+    git(tmp_path, "init", "-q", "-b", DEFAULT_BRANCH, str(seed))
+    git(seed, "remote", "add", "origin", str(origin))
+    repos = Repos(tmp_path, origin, seed, work)
+    repos.commit(seed, "a.txt")
+    repos.push_seed()
+    git(origin, "symbolic-ref", "HEAD", f"refs/heads/{DEFAULT_BRANCH}")
+    git(tmp_path, "clone", "-q", str(origin), str(work))
+    return repos
+
+
+def run_resolve(cwd: Path, *args: str) -> tuple[str, str, dict, int]:
+    """Run the resolver; returns (subcommand, word, key=value fields, exit code)."""
+    result = subprocess.run(
+        [sys.executable, str(SCRIPT), *args],
+        cwd=cwd,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    lines = [ln for ln in result.stdout.splitlines() if ln.strip()]
+    assert len(lines) == 1, (
+        f"expected one result line, got {result.stdout!r} / {result.stderr!r}"
+    )
+    parts = lines[0].split()
+    assert parts[0] == "RESOLVE", lines[0]
+    fields = dict(p.split("=", 1) for p in parts[3:] if "=" in p)
+    return parts[1], parts[2], fields, result.returncode
+
+
+def snapshot(repo: Path) -> tuple[str, str]:
+    """Every ref and every tag name: what a read-only subcommand must leave alone."""
+    return (
+        git(repo, "for-each-ref", "--format=%(refname) %(objectname)"),
+        git(repo, "tag", "--list"),
+    )
diff --git a/tests/skills/test_post_release_resolve.py b/tests/skills/test_post_release_resolve.py
new file mode 100644
index 000000000..1cc6315f0
--- /dev/null
+++ b/tests/skills/test_post_release_resolve.py
@@ -0,0 +1,175 @@
+"""Behaviour of scripts/resolve.py (issue 1386, findings M1, M4, M8, M9).
+
+Every case runs the script against real git repositories: a local bare `origin`, a seed clone
+that pushes to it and a `work` clone the script runs in (tests/skills/post_release_fixtures.py).
+No network is used. The tests that came first in the history failed with "script not found".
+"""
+
+import re
+
+import pytest
+
+from tests.skills.post_release_fixtures import (
+    SCRIPT,
+    git,
+    make_repos,
+    run_resolve,
+    snapshot,
+)
+
+
+def _tag(repos, version):
+    sub, word, fields, code = run_resolve(repos.work, "tag", version)
+    assert sub == "tag" and code == 0
+    return word, fields
+
+
+# --- the exact tag lookup (M4: the tag must be the published tag) ---------------------------------
+
+
+def test_same_commit_annotated_origin_and_lightweight_local_is_ok(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.tag_seed("v1.4.1", annotated=True)
+    repos.tag_work("v1.4.1", commit, annotated=False)
+    word, fields = _tag(repos, "v1.4.1")
+    assert word == "TAG_OK"
+    assert fields["local_commit"] == fields["origin_commit"] == commit
+
+
+def test_annotated_on_both_sides_compares_commits_not_tag_objects(tmp_path):
+    # Two annotated tags of one commit are two different tag objects: only the commit is compared.
+    repos = make_repos(tmp_path)
+    commit = repos.tag_seed("v1.4.1", annotated=True)
+    repos.tag_work("v1.4.1", commit, annotated=True)
+    word, fields = _tag(repos, "v1.4.1")
+    assert word == "TAG_OK"
+    assert fields["local_commit"] == commit
+
+
+@pytest.mark.parametrize("annotated", [True, False])
+def test_same_name_at_different_commits_is_tag_differs(tmp_path, annotated):
+    repos = make_repos(tmp_path)
+    origin_commit = repos.tag_seed("v1.0", annotated=annotated)
+    other = repos.commit(repos.work, "local-only.txt")
+    repos.tag_work("v1.0", other, annotated=annotated)
+    word, fields = _tag(repos, "v1.0")
+    assert word == "TAG_DIFFERS"
+    assert fields["local_commit"] == other
+    assert fields["origin_commit"] == origin_commit
+    assert other != origin_commit
+
+
+def test_local_tag_only_is_reported_as_local_only(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_work("v2.0.0", repos.commit(repos.work, "b.txt"))
+    word, fields = _tag(repos, "v2.0.0")
+    assert word == "TAG_LOCAL_ONLY"
+    assert fields["origin_commit"] == "-"
+
+
+def test_origin_only_tag_is_reported_so_the_fetch_can_bring_it(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.tag_seed("v3.0.0")
+    word, fields = _tag(repos, "v3.0.0")
+    assert word == "TAG_ORIGIN_ONLY"
+    assert fields["local_commit"] == "-"
+    assert fields["origin_commit"] == commit
+
+
+def test_missing_tag_is_reported_as_missing(tmp_path):
+    repos = make_repos(tmp_path)
+    word, fields = _tag(repos, "v9.9.9")
+    assert word == "TAG_MISSING"
+    assert "similar" not in fields
+
+
+# --- partial and nested names never count (the `ls-remote` query matches by tail) -----------------
+
+
+def test_only_a_longer_name_exists_is_missing_and_lists_it(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.tag_seed("v1.4.10")
+    repos.tag_work("v1.4.11", repos.commit(repos.work, "c.txt"))
+    word, fields = _tag(repos, "v1.4.1")
+    assert word == "TAG_MISSING"
+    assert fields["similar"].split(",") == ["v1.4.10", "v1.4.11"]
+
+
+def test_nested_tail_names_are_not_the_tag(tmp_path):
+    # `git ls-remote origin refs/tags/v1.4.1` also prints refs whose NAME ENDS with that text.
+    repos = make_repos(tmp_path)
+    repos.tag_seed("team/v1.4.1")
+    git(repos.seed, "push", "-q", "origin", "HEAD:refs/heads/refs/tags/v1.4.1")
+    # The query really does print the branch whose name ends with the tag name ...
+    raw = git(
+        repos.work, "ls-remote", "origin", "refs/tags/v1.4.1", "refs/tags/v1.4.1^{}"
+    )
+    assert "refs/heads/refs/tags/v1.4.1" in raw
+    # ... and the resolver does not take it for the tag.
+    word, fields = _tag(repos, "v1.4.1")
+    assert word == "TAG_MISSING"
+    assert "origin_commit" in fields and fields["origin_commit"] == "-"
+
+
+@pytest.mark.parametrize("bad", ["v1.*", "v1.[0-9]", "v1?", "v1..2", "", "v1 2"])
+def test_a_name_git_refuses_is_a_bad_name(tmp_path, bad):
+    repos = make_repos(tmp_path)
+    sub, word, _fields, code = run_resolve(repos.work, "tag", bad)
+    assert (sub, word, code) == ("tag", "TAG_BAD_NAME", 0)
+
+
+# --- origin not answering ---------------------------------------------------------------------
+
+
+def test_unreachable_origin_and_no_local_tag_is_unreachable(tmp_path):
+    repos = make_repos(tmp_path)
+    repos.break_origin()
+    word, fields = _tag(repos, "v1.0.0")
+    assert word == "TAG_UNREACHABLE"
+    assert fields["origin_commit"] == "unreachable"
+
+
+def test_unreachable_origin_with_a_local_tag_is_local_unverified(tmp_path):
+    repos = make_repos(tmp_path)
+    commit = repos.tag_seed("v1.0.0")
+    repos.tag_work("v1.0.0", commit)
+    repos.break_origin()
+    word, fields = _tag(repos, "v1.0.0")
+    assert word == "TAG_LOCAL_UNVERIFIED"
+    assert fields["local_commit"] == commit
+
+
+# --- the tag subcommand writes nothing ---------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "scenario", ["ok", "differs", "local-only", "origin-only", "missing", "unreachable"]
+)
+def test_tag_subcommand_leaves_every_ref_and_tag_alone(tmp_path, scenario):
+    repos = make_repos(tmp_path)
+    if scenario == "ok":
+        repos.tag_work("v1.0", repos.tag_seed("v1.0"))
+    elif scenario == "differs":
+        repos.tag_seed("v1.0")
+        repos.tag_work("v1.0", repos.commit(repos.work, "d.txt"))
+    elif scenario == "local-only":
+        repos.tag_work("v1.0", repos.commit(repos.work, "d.txt"))
+    elif scenario == "origin-only":
+        repos.tag_seed("v1.0")
+    elif scenario == "unreachable":
+        repos.break_origin()
+    before = snapshot(repos.work)
+    status_before = git(repos.work, "status", "--porcelain")
+    _tag(repos, "v1.0")
+    assert snapshot(repos.work) == before
+    assert git(repos.work, "status", "--porcelain") == status_before
+
+
+# --- shape of the script itself ----------------------------------------------------------------
+
+
+def test_script_builds_no_shell_string_and_names_no_branch():
+    text = SCRIPT.read_text(encoding="utf-8")
+    assert "shell=True" not in text
+    assert "os.system" not in text
+    assert re.search(r"\b(main|master|integration)\b", text) is None

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
