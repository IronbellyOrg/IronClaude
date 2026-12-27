591befe6d0bd3981d45abc10b6696f7ba2de4dc8
Review one task for spec compliance.

Task brief: ## Task 3: Check the repository argument with one pattern

Use the pattern `_REPO` of `issue_prepare.py`, matched with `fullmatch`, in `issue_criteria.py` (`extract --repo`), `estimate_lookup.py` (`classify` and `apply`), `fetch_candidates.py`, `find_related_comment.py`, `precedent_lookup.py`, `clickup_claim.py` and `repo_name` in `orca_worktree.py`. Each refuses a bad value the way that script already refuses a bad argument, before any process is started. `origin_repo.py` is not changed (C-0857). The pattern is stricter than GitHub: it refuses a repository name that starts with `.`, `_` or `-` or is over 100 characters, and an owner that starts with `-`, holds `_` or `.`, or is over 39 characters, as `issue_prepare.py` already does in the claim (R2:F4).

Acceptance criteria:
- `HOST/owner/repo`, `../..` and `owner/..` are refused by each of the eight scripts and start no process; `IronbellyOrg/IronClaude` passes. A test fails without the change.
- A test reads the eight scripts and fails when one holds a different pattern.
- `uv run pytest tests/skills tests/estimate -q -k "clickup or orca or precedent or find_comment or estimate or issue_criteria or fetch_candidates"` passes (R2:F7, F8).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:119


AC ids in order:
T3.AC1: `HOST/owner/repo`, `../..` and `owner/..` are refused by each of the eight scripts and start no process; `IronbellyOrg/IronClaude` passes. A test fails without the change.
T3.AC2: A test reads the eight scripts and fails when one holds a different pattern.
T3.AC3: `uv run pytest tests/skills tests/estimate -q -k "clickup or orca or precedent or find_comment or estimate or issue_criteria or fetch_candidates"` passes (R2:F7, F8).
T3.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:119

Coordinator instruction given during the build; it overrides the task text where they differ: [coordinator] Part 4 approved; the exact line is in your orchestration messages. In the build: a link pointing to nothing is replaced. The task is still yours.
Global constraints: 

- One pull request for this part; no follow-up issues.
- Not a task (F7): after `/sc:implement` and the checks, commit the change, fill the `<commit>` slots, and open the pull request with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`.
- Do not weaken any guard or check. Do not edit an existing test to make a change pass, except to add cases, and to raise the frozen-file count in `test_allowed_files_eval.py` from 7 to 8 (F2).
- `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` stay on the standard library only: they import no sibling script.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`. Do not edit `refs/estimate.md`.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 591befe6d0bd3981d45abc10b6696f7ba2de4dc8
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py b/src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py
index 34fa16e0f1..603b24731e 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py
@@ -77,7 +77,7 @@ DEFAULT_MAX_PAGES = 20
 FIRST_PAGE = 0
 TIMEOUT_SECONDS = 30
 MAX_RETRY_WAIT = 60  # the longest Retry-After, in seconds, that is waited out
-_REPO = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 
 
 class ClickUpError(Exception):
@@ -254,7 +254,7 @@ def parse_args(argv: list[str] | None) -> argparse.Namespace:
     args = parser.parse_args(argv)
     if args.issue_number <= 0:
         parser.error("--issue-number must be a positive integer")
-    if not _REPO.match(args.repo):
+    if not _REPO.fullmatch(args.repo):
         parser.error("--repo must be owner/repo")
     expected = f"https://github.com/{args.repo}/issues/{args.issue_number}"
     if args.issue_url.rstrip("/").lower() != expected.lower():
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index a63c492135..5feb218783 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -302,6 +302,15 @@ from pathlib import Path
 
 # Hours: ASCII digits only, bounded length so the exact sum stays exact.
 _HOURS_NUMBER = re.compile(r"^[0-9]{1,30}(?:\.[0-9]{1,30})?$")
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
+
+
+def _repo_name(text: str) -> str:
+    if not _REPO.fullmatch(text):
+        raise argparse.ArgumentTypeError("--repo must look like owner/repo")
+    return text
+
+
 _HOURS_FIELD = re.compile(r"^(?P<value>\S+) hours$")
 _TOKEN = re.compile(r"^[^\s|]+$")
 _FIELD_SEPARATOR = re.compile(r"\s*\|\s*")
@@ -2088,7 +2097,9 @@ def build_parser() -> argparse.ArgumentParser:
         help="map the predicted paths of the breakdown to registry entries",
     )
     classify.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
-    classify.add_argument("--repo", required=True, metavar="OWNER/REPO")
+    classify.add_argument(
+        "--repo", required=True, type=_repo_name, metavar="OWNER/REPO"
+    )
     classify.add_argument("--root", required=True, metavar="REPO_ROOT")
     classify.add_argument("--issue", default=None, metavar="ISSUE_JSON")
     classify.add_argument("--constants", default=None, metavar="ESTIMATE_MD")
@@ -2104,7 +2115,7 @@ def build_parser() -> argparse.ArgumentParser:
     apply.add_argument("--classified", required=True, metavar="CLASSIFIED_JSON")
     apply.add_argument("--table", required=True, metavar="TABLE_JSON")
     apply.add_argument("--constants", required=True, metavar="ESTIMATE_MD")
-    apply.add_argument("--repo", required=True, metavar="OWNER/REPO")
+    apply.add_argument("--repo", required=True, type=_repo_name, metavar="OWNER/REPO")
     apply.add_argument("--root", required=True, metavar="REPO_ROOT")
     apply.add_argument("--phase-override", type=int, choices=(1, 2, 3), default=None)
     apply.add_argument("--out", default=None, metavar="RUN_FOLDER")
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
index 65caf02f74..cb4a22dc66 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
@@ -48,7 +48,7 @@ PART_SIZE = 100
 SUMMARY_CHARS = 500
 MAX_NAMES = 8
 GH_TIMEOUT = 600
-_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 _JQ = (
     ".[] | if .pull_request then {pull_request: true} else {number, id, title, state,"
     " url: .html_url, body, labels: [.labels[].name]} end"
@@ -175,7 +175,7 @@ def main(argv: list[str] | None = None) -> int:
     parser.add_argument("--repo", required=True, help="owner/repo of the origin remote")
     parser.add_argument("--out", required=True, help="directory for the output files")
     args = parser.parse_args(argv)
-    if not _REPO.match(args.repo):
+    if not _REPO.fullmatch(args.repo):
         _fail("--repo must look like owner/repo")
     out_dir = Path(args.out)
     try:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py b/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
index 62cecd8630..ddb406d875 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
@@ -30,7 +30,7 @@ import sys
 from pathlib import Path
 
 MARKER = "<!-- sc:issue:create-related -->"
-REPO_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
+REPO_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 TIMEOUT = 120
 
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 574ea61254..331b6b9d4a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -54,6 +54,7 @@ import sys
 import tempfile
 from pathlib import Path
 
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 EXIT_BAD_INPUT = 2
 EXIT_INTEGRITY = 3
 EXIT_NO_BLOCK = 4
@@ -533,6 +534,8 @@ def cmd_extract(args: argparse.Namespace) -> int:
         if args.body_file:
             body = _read_text(Path(args.body_file))
         elif args.repo:
+            if not _REPO.fullmatch(args.repo):
+                raise CriteriaError(EXIT_BAD_INPUT, "--repo must look like owner/repo")
             body = _fetch_body(args.repo, args.number)
         else:
             raise CriteriaError(EXIT_BAD_INPUT, "extract needs --repo or --body-file")
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 4ccc130802..4c34f212bd 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -2358,10 +2358,11 @@ def issue_number(text: str) -> int:
     return int(text)
 
 
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
+
+
 def repo_name(text: str) -> str:
-    if not re.fullmatch(
-        r"[A-Za-z0-9_][A-Za-z0-9._-]*/[A-Za-z0-9_][A-Za-z0-9._-]*", text
-    ):
+    if not _REPO.fullmatch(text):
         raise argparse.ArgumentTypeError("must look like owner/repo")
     return text
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
index a191e4091f..a883aa5b32 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
@@ -131,7 +131,7 @@ RESULT_KEYS = (
     "derived",
 )
 
-_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 _MERGE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
 _BASE = re.compile(r"^[A-Za-z0-9._/-]{1,100}$")
 _KIND = re.compile(r"^[a-z][a-z0-9-]{1,39}$")
diff --git a/tests/skills/test_issue_repo_argument.py b/tests/skills/test_issue_repo_argument.py
new file mode 100644
index 0000000000..4b857a456f
--- /dev/null
+++ b/tests/skills/test_issue_repo_argument.py
@@ -0,0 +1,68 @@
+"""One pattern for ``--repo`` in every script that takes it (issue 1777, part 4)."""
+
+from __future__ import annotations
+
+import os
+import re
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+SCRIPTS = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-issue-protocol/scripts"
+)
+
+# script -> the arguments that go with --repo, enough to reach its check
+COMMANDS = {
+    "issue_criteria": ["extract", "--number", "1", "--out", "criteria.md"],
+    "estimate_lookup": ["classify", "--in", "run.md", "--root", "."],
+    "fetch_candidates": ["--out", "out"],
+    "find_related_comment": ["--issue", "1", "--description", "d.md"],
+    "precedent_lookup": ["find", "--root", ".", "--ref", "HEAD", "--issue", "1"],
+    "clickup_claim": ["--issue-url", "u", "--issue-number", "1"],
+    "orca_worktree": ["prompt", "--template", "t", "--level", "full"],
+    "issue_prepare": ["--issue", "1"],
+}
+TAIL = {"precedent_lookup": ["--out", "p.md"]}
+TAIL["orca_worktree"] = ["--number", "1", "--out", "prompt.md"]
+
+
+@pytest.mark.parametrize("bad", ["example.com/owner/repo", "../..", "owner/.."])
+@pytest.mark.parametrize("name", sorted(COMMANDS))
+def test_a_bad_repository_is_refused_before_any_process(name, bad, tmp_path):
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    started = tmp_path / "started"
+    for tool in ("gh", "git", "orca", "jq"):
+        fake = bin_dir / tool
+        fake.write_text(f"#!/bin/sh\necho {tool} >> '{started}'\nexit 1\n")
+        fake.chmod(0o755)
+    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
+    env["HOME"] = str(tmp_path)
+    args = [*COMMANDS[name], "--repo", bad, *TAIL.get(name, [])]
+    done = subprocess.run(
+        [sys.executable, "-B", str(SCRIPTS / f"{name}.py"), *args],
+        cwd=tmp_path,
+        env=env,
+        capture_output=True,
+        text=True,
+        timeout=60,
+    )
+    assert done.returncode != 0
+    assert "repo" in (done.stdout + done.stderr)
+    assert not started.exists(), started.read_text()
+
+
+def test_every_script_holds_the_same_pattern():
+    found = {}
+    for name in COMMANDS:
+        source = (SCRIPTS / f"{name}.py").read_text(encoding="utf-8")
+        match = re.search(r'^(?:_REPO|REPO_RE) = re\.compile\(r"(.*)"\)$', source, re.M)
+        assert match, name
+        found[name] = match[1]
+    assert set(found.values()) == {found["issue_prepare"]}, found
+    pattern = re.compile(found["issue_prepare"])
+    assert pattern.fullmatch("IronbellyOrg/IronClaude")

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
