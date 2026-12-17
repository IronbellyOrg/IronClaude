9ba4f71216dbf8ee9769ade00ab8ff332938499a
Review one task for spec compliance.

Task brief: ## Task 1: Add worktree_same_repo to the pure core and test the head binding against a named folder

Add `worktree_same_repo(target_common_dir, current_common_dir)` to `src/superclaude/pr_submit/fsm.py`, directly after `pr_head_ok` (line 661). Both arguments are the absolute path of the repository's shared data folder that the SKILL prints for the named folder and for the current folder. Return true only when both are non-empty absolute strings that are equal after `posixpath.normpath` (add `import posixpath` to the imports of `fsm.py`, which has no path import today); return false for `None`, an empty string, `"null"` or a relative path. It is a pure string check like `pr_head_ok`: write no `git` or `gh` word in the code or the docstring (use "the repository's shared data folder"). Also give `build_arg_parser` a `--worktree` option (default `None`), `SkillArgs` a `worktree: str | None = None` field and `parse_args` its return value `worktree=ns.worktree`, and add a parse case to the new test file (default `None`, `--worktree /x` gives `"/x"`). Do not export `worktree_same_repo` from `src/superclaude/pr_submit/__init__.py` (`pr_head_ok` is not exported either; the SKILL imports from `superclaude.pr_submit.fsm`).

Create `tests/pr_submit/test_worktree_binding.py`. Reuse `make_repos` and `Repos` from `tests/pr_submit/test_conflict_scripts.py`. Cases: pure `worktree_same_repo` truth table (equal, trailing slash, different folders, relative, empty, `None`, `"null"`); a real-version-control case where the coordinator checkout `repos.work` is switched to a branch named `coordinator` and a commit is made and pushed on `pr` first (`make_repos` pushes only `main`, and `pr` starts at the same commit as the coordinator branch) and a linked worktree is added for `pr`: reading the branch and commit of the current folder and feeding `pr_head_ok` gives False (this is the failing-without-the-change case: `pr_head_mismatch`), reading them with `-C <worktree>` gives True for the published head; a commit made in the linked worktree and not published makes `pr_head_ok` False again (commit differs); `worktree_same_repo` is True for the linked worktree and False for the common folder of a second, unrelated repository.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_worktree_binding.py -q` passes, and the head-binding case fails when the reads use the current folder instead of the named one. Without the change the file fails first at the import of `worktree_same_repo`, so the proof that the binding reads the named folder is that case plus Task 6's `$WT` bullet pin and Task 2's script tests.
- `tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens` still passes with the edited `fsm.py`.
- The existing callers of `pr_head_ok` keep passing unchanged: `tests/pr_submit/test_pre_pr_checks.py` (head-binding tests) and `tests/pr_submit/test_conflict_e2e.py` (`head_check`, `pre_push_guard`).
- `pr_head_ok` and `pr_branch_ok` are not edited.

AC ids: T1.AC1 = `uv run pytest tests/pr_submit/test_worktree_binding.py -q` passes, and the head-binding case fails when the reads use the current folder instead of the named one. Without the change the file fails first at the import of `worktree_same_repo`, so the proof that the binding reads the named folder is that case plus Task 6's `$WT` bullet pin and Task 2's script tests.; T1.AC2 = `tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens` still passes with the edited `fsm.py`.; T1.AC3 = The existing callers of `pr_head_ok` keep passing unchanged: `tests/pr_submit/test_pre_pr_checks.py` (head-binding tests) and `tests/pr_submit/test_conflict_e2e.py` (`head_check`, `pre_push_guard`).; T1.AC4 = `pr_head_ok` and `pr_branch_ok` are not edited.
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: 9ba4f71216dbf8ee9769ade00ab8ff332938499a
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index a20aee0fb..75309e693 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -20,6 +20,7 @@ from __future__ import annotations
 
 import argparse
 import json
+import posixpath
 import re
 from dataclasses import dataclass, field
 from typing import Callable
@@ -85,6 +86,7 @@ class SkillArgs:
     conflict_max_tier: int = DEFAULT_CONFLICT_MAX_TIER
     merge_guard: str = DEFAULT_MERGE_GUARD
     frozen_head: bool = False
+    worktree: str | None = None
 
     @property
     def armed(self) -> bool:
@@ -132,6 +134,7 @@ def build_arg_parser() -> argparse.ArgumentParser:
         default=DEFAULT_MERGE_GUARD,
     )
     parser.add_argument("--frozen-head", dest="frozen_head", action="store_true")
+    parser.add_argument("--worktree", default=None)
     return parser
 
 
@@ -174,6 +177,7 @@ def parse_args(argv: list[str]) -> SkillArgs:
         conflict_max_tier=conflict_max_tier,
         merge_guard=ns.merge_guard,
         frozen_head=ns.frozen_head,
+        worktree=ns.worktree,
     )
 
 
@@ -685,6 +689,25 @@ def pr_head_ok(
     return local_sha.lower() == head_ref_oid.lower()
 
 
+def worktree_same_repo(
+    target_common_dir: str | None, current_common_dir: str | None
+) -> bool:
+    """Whether a named folder belongs to the same repository as the current folder.
+
+    Both arguments are the absolute path of the repository's shared data folder that the
+    SKILL prints for the named folder and for the current folder. True only when both are
+    non-empty absolute strings that are equal after ``posixpath.normpath``; ``None``, an
+    empty string, ``"null"`` or a relative path fail closed. Core-pure: a pure string
+    check, like ``pr_head_ok``.
+    """
+    for path in (target_common_dir, current_common_dir):
+        if not isinstance(path, str) or path == "null" or not posixpath.isabs(path):
+            return False
+    return posixpath.normpath(target_common_dir) == posixpath.normpath(
+        current_common_dir
+    )
+
+
 def push_parent_ok(target_parents: list[str] | None, pre_push_sha: str | None) -> bool:
     """Whether the commit about to be pushed is exactly one commit on top of the PR head.
 
diff --git a/tests/pr_submit/test_worktree_binding.py b/tests/pr_submit/test_worktree_binding.py
new file mode 100644
index 000000000..dac7cddaf
--- /dev/null
+++ b/tests/pr_submit/test_worktree_binding.py
@@ -0,0 +1,105 @@
+"""The head binding against a named folder (issue 1366, ``--worktree``).
+
+``worktree_same_repo`` is a pure string check on the repository's shared data folder.
+The real-version-control cases show why the binding must read the named folder: the
+coordinator checkout sits on another branch than the pull request head, so reads of the
+current folder halt with ``pr_head_mismatch`` while reads of the named folder bind.
+All repositories live in pytest temporary folders (``make_repos``).
+"""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+import pytest
+
+from superclaude.pr_submit.fsm import parse_args, pr_head_ok, worktree_same_repo
+from tests.pr_submit.test_conflict_scripts import GIT, Repos, make_repos
+
+needs_git = pytest.mark.skipif(GIT is None, reason="git is not available here")
+
+
+@pytest.mark.parametrize(
+    ("target", "current", "expected"),
+    [
+        ("/r/.git", "/r/.git", True),
+        ("/r/.git/", "/r/.git", True),
+        ("/r/./.git", "/r/.git", True),
+        ("/r/.git", "/other/.git", False),
+        (".git", ".git", False),
+        ("/r/.git", "rel/.git", False),
+        ("", "/r/.git", False),
+        ("/r/.git", "", False),
+        (None, "/r/.git", False),
+        ("/r/.git", None, False),
+        ("null", "/r/.git", False),
+        ("/r/.git", "null", False),
+    ],
+)
+def test_worktree_same_repo_truth_table(target, current, expected):
+    assert worktree_same_repo(target, current) is expected
+
+
+def test_worktree_option_parses():
+    assert parse_args([]).worktree is None
+    assert parse_args(["--worktree", "/x"]).worktree == "/x"
+
+
+def _common_dir(repos: Repos, folder: Path) -> str:
+    return repos.git(
+        folder, "rev-parse", "--path-format=absolute", "--git-common-dir"
+    ).strip()
+
+
+def _read(repos: Repos, cwd: Path, *, named: Path | None = None) -> tuple[str, str]:
+    """Branch and commit as the SKILL reads them: of ``cwd``, or ``-C <named>``."""
+    prefix = ["-C", str(named)] if named else []
+    branch = repos.git(cwd, *prefix, "branch", "--show-current").strip()
+    sha = repos.git(cwd, *prefix, "rev-parse", "HEAD").strip()
+    return branch, sha
+
+
+@pytest.fixture
+def bound(tmp_path: Path):
+    """Coordinator checkout on ``coordinator``; ``pr`` published and checked out in a
+    linked worktree. Returns ``(repos, linked, published_sha)``."""
+    repos = make_repos(tmp_path)
+    repos.git(repos.work, "checkout", "-q", "-b", "coordinator")
+    linked = tmp_path / "linked"
+    repos.git(repos.work, "worktree", "add", "-q", str(linked), "pr")
+    published = repos.commit(linked, {"pr.txt": "pr\n"}, "pr change")
+    repos.git(linked, "push", "-q", "origin", "pr:pr")
+    return repos, linked, published
+
+
+@needs_git
+def test_head_binding_reads_the_named_folder(bound):
+    repos, linked, published = bound
+    # Reads of the current folder: other branch, other commit -> pr_head_mismatch.
+    branch, sha = _read(repos, repos.work)
+    assert branch == "coordinator"
+    assert not pr_head_ok(branch, sha, "pr", published, False)
+    # Reads of the named folder bind to the published head.
+    branch, sha = _read(repos, repos.work, named=linked)
+    assert (branch, sha) == ("pr", published)
+    assert pr_head_ok(branch, sha, "pr", published, False)
+
+
+@needs_git
+def test_unpublished_commit_in_the_named_folder_breaks_the_binding(bound):
+    repos, linked, published = bound
+    repos.commit(linked, {"local.txt": "local\n"}, "not published")
+    branch, sha = _read(repos, repos.work, named=linked)
+    assert branch == "pr"
+    assert sha != published
+    assert not pr_head_ok(branch, sha, "pr", published, False)
+
+
+@needs_git
+def test_same_repo_check_on_real_common_dirs(bound, tmp_path: Path):
+    repos, linked, _ = bound
+    current = _common_dir(repos, repos.work)
+    assert worktree_same_repo(_common_dir(repos, linked), current)
+    other = tmp_path / "other"
+    repos.git(tmp_path, "init", "-q", "-b", "main", str(other))
+    assert not worktree_same_repo(_common_dir(repos, other), current)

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
