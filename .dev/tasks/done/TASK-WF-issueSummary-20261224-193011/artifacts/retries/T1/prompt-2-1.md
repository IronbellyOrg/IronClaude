a6c2842ae6b94d4cc47caf71d542b0f83618fb07
Review one task for spec compliance.

Task brief: ## Task 1: Call the summary header checker from the commit rules

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its copy `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`), make `decide` call the existing `parse_summary_header` and refuse with a new rule `H1`, listed in `RULE_IDS`. Try it after the deleted, spool, unchanged-move and fixture-log exits and before the `E1` size checks (N1). The module stays standard library only.

Which files are checked:
- only a path under `.dev/implement/`, or under `.dev/tasks/` with a folder named `artifacts`;
- never a source file (`SOURCE_NAMES`) or a planning document (the same `PLANNING_NAMES` and `PLANNING_DIRS` test that `is_generated_artifact` uses, shared by both);
- always: `extras-<k>.md`, `extras-<k>-<j>.md` and `attempt-<k>.md` inside a `retries` folder, which only `superclaude evidence capture` writes;
- otherwise: a file with any line outside a code fence that starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, so a damaged header is refused even when its `raw:` line is gone.

A deleted file, a file moved unchanged with its whole package and the `.dev/releases/` fixture log stay allowed, as now. The refusal has its own line, naming the path and the checker's reason and never file content: `EVIDENCE-H1: <path> summary header: <reason>; leave this file and report it; never wrap it with --from or a copy` (N2).

`superclaude evidence check` (`src/superclaude/cli/evidence/cli.py`) and the `/sc:git` commit planner (`vcs_plan.py`, function `_bulky_lines`) both call `decide` and `refusal_line`, so they need no code change.

One existing test sample breaks under this rule: `test_a_summary_and_an_elided_prompt_are_planned` in `tests/vcs/test_stage_plan_bulky_evidence.py` stages `result: pass` followed by a `@@ raw 1-2` line in `t1.md` with no header. Replace that sample with a complete valid summary (every header line through `raw:`, then a kept block), and keep the test's assertions.

Acceptance criteria:
- T1.AC1: `tests/vcs/test_evidence_policy.py` has `H1` rows in its rule table and shows these refused: a wrong header line; a header whose `raw:` line is gone; a broken file that holds only one sign, one case each for `raw: .dev/evidence/`, `summary: kind=` and `@@ raw `; and a file with no header at all named `extras-<k>.md`, `extras-<k>-<j>.md` and `attempt-<k>.md` in a `retries` folder, one case each. It also shows an oversized damaged `attempt-<k>.md` refused as `H1`, not `E1` (N1).
- T1.AC2: The same file shows these allowed: a `not run` note (`LC-<n> result: not run`, `argv:`, `issue: pending coordinator`), a planning document that quotes a header, a header quoted inside a code fence, a broken header outside the two checked places, and an unchanged whole-package move of a broken summary.
- T1.AC3: A test in `tests/evidence/test_check.py` stages a summary with a damaged header and `superclaude evidence check --staged` exits 1 with the `EVIDENCE-H1:` line, and exits 0 for the summary that `capture` wrote.
- T1.AC4: The new rule, loaded from this checkout, refuses none of the files tracked under `.dev/` at the start of the task; the count of files checked and refused is recorded in ./artifacts/t1-tracked-files.md.
- T1.AC5: Dependents keep working: `tests/evidence/`, `tests/vcs/test_evidence_policy.py`, `tests/vcs/test_stage_plan_bulky_evidence.py` and `tests/skills/test_implement_evidence.py` pass, and the plugin copy stays byte-identical.
- T1.AC6: Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547
Global constraints: ## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator direction in the Source (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.
- While building, run only the affected test files. The full suite runs once, right before the commit.
Start sha: a6c2842ae6b94d4cc47caf71d542b0f83618fb07
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
index d7a7bb333..8dfe6e4cb 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
@@ -18,8 +18,14 @@ LINE_LIMIT = 1000
 BYTE_LIMIT = 200000
 
 SPOOL_DIR = ".dev/evidence/"
-# Guard rules in the order they are tried; X1 is the exception to E1.
-RULE_IDS = ("E4", "E1", "X1")
+# Guard rules in the order they are tried; X1 is the exception to H1 and E1.
+RULE_IDS = ("E4", "H1", "E1", "X1")
+
+# H1: files only ``superclaude evidence capture`` writes, and lines only a summary has.
+_CAPTURE_ONLY = re.compile(r"(?:extras-[0-9]+(?:-[0-9]+)?|attempt-[0-9]+)\.md")
+_HEADER_SIGNS = (f"raw: {SPOOL_DIR}", "summary: kind=", "@@ raw ")
+# As in Markdown, a backtick run with a later backtick on its line is inline code.
+_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")
 
 # Planning documents are checked first and win over every generated pattern. The folders
 # do not protect logs.
@@ -79,16 +85,47 @@ def _named(name: str, patterns: tuple[str, ...]) -> bool:
     return any(fnmatchcase(name, pattern) for pattern in patterns)
 
 
+def _is_authored(path: str, name: str) -> bool:
+    """Source files and planning documents: no rule on content or size reaches them."""
+    return (
+        _named(name, SOURCE_NAMES)
+        or _named(name, PLANNING_NAMES)
+        or (path.startswith(PLANNING_DIRS) and not _named(name, LOG_NAMES))
+    )
+
+
+def _needs_header(path: str, content: str) -> bool:
+    """H1: say whether the file at ``path`` must start as a valid summary.
+
+    A summary with no header line at all, under any other name, is not noticed.
+    """
+    *folders, name = path.split("/")
+    if not (
+        path.startswith(".dev/implement/")
+        or (path.startswith(".dev/tasks/") and "artifacts" in folders)
+    ) or _is_authored(path, name):
+        return False
+    if "retries" in folders and _CAPTURE_ONLY.fullmatch(name):
+        return True
+    fence = ""
+    for line in content.splitlines():
+        mark = _FENCE.match(line)
+        if fence:  # a quoted header is not a header
+            if mark and mark[1].startswith(fence) and not line[mark.end() :].strip():
+                fence = ""
+        elif mark:
+            fence = mark[1]
+        elif line.startswith(_HEADER_SIGNS):
+            return True
+    return False
+
+
 def is_generated_artifact(path: str, content: str) -> bool:
     """Say whether the file at ``path`` holding ``content`` is a generated artifact."""
     if not path.startswith(".dev/"):
         return False
     *folders, name = path.split("/")
-    if _named(name, SOURCE_NAMES):
-        return False
-    if _named(name, PLANNING_NAMES) or (
-        path.startswith(PLANNING_DIRS) and not _named(name, LOG_NAMES)
-    ):
+    if _is_authored(path, name):
         return False
     if _named(name, GENERATED_NAMES) or content.startswith("diff --git "):
         return True
@@ -141,11 +178,13 @@ def decide(fact: Fact) -> Allow | Refuse:
         return Allow()
     if fact.path.startswith(SPOOL_DIR):
         return Refuse("E4", "1 spool file", "0")
-    if (
-        fact.moved_unchanged
-        or _is_fixture_log(fact.path)
-        or not is_generated_artifact(fact.path, fact.content)
-    ):
+    if fact.moved_unchanged or _is_fixture_log(fact.path):
+        return Allow()
+    if _needs_header(fact.path, fact.content):
+        header = parse_summary_header(fact.content)
+        if isinstance(header, HeaderError):
+            return Refuse("H1", header.reason, "")
+    if not is_generated_artifact(fact.path, fact.content):
         return Allow()
     # Newlines, plus one for an unterminated last line.
     lines = fact.content.count("\n") + (fact.content[-1:] not in ("", "\n"))
@@ -163,6 +202,13 @@ def decide_range(facts: Iterable[Fact]) -> list[Allow | Refuse]:
 
 def refusal_line(path: str, refusal: Refuse) -> str:
     """The one line shown for a refused file; it never carries file content."""
+    if (
+        refusal.rule == "H1"
+    ):  # ``measure`` is the checker's reason, and there is no limit
+        return (
+            f"EVIDENCE-H1: {path} summary header: {refusal.measure}; "
+            "leave this file and report it; never wrap it with --from or a copy"
+        )
     return (
         f"EVIDENCE-{refusal.rule}: {path} {refusal.measure} > {refusal.limit}; "
         "write raw output with 'superclaude evidence capture' and commit the summary"
diff --git a/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py b/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
index d7a7bb333..8dfe6e4cb 100644
--- a/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
+++ b/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
@@ -18,8 +18,14 @@ LINE_LIMIT = 1000
 BYTE_LIMIT = 200000
 
 SPOOL_DIR = ".dev/evidence/"
-# Guard rules in the order they are tried; X1 is the exception to E1.
-RULE_IDS = ("E4", "E1", "X1")
+# Guard rules in the order they are tried; X1 is the exception to H1 and E1.
+RULE_IDS = ("E4", "H1", "E1", "X1")
+
+# H1: files only ``superclaude evidence capture`` writes, and lines only a summary has.
+_CAPTURE_ONLY = re.compile(r"(?:extras-[0-9]+(?:-[0-9]+)?|attempt-[0-9]+)\.md")
+_HEADER_SIGNS = (f"raw: {SPOOL_DIR}", "summary: kind=", "@@ raw ")
+# As in Markdown, a backtick run with a later backtick on its line is inline code.
+_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")
 
 # Planning documents are checked first and win over every generated pattern. The folders
 # do not protect logs.
@@ -79,16 +85,47 @@ def _named(name: str, patterns: tuple[str, ...]) -> bool:
     return any(fnmatchcase(name, pattern) for pattern in patterns)
 
 
+def _is_authored(path: str, name: str) -> bool:
+    """Source files and planning documents: no rule on content or size reaches them."""
+    return (
+        _named(name, SOURCE_NAMES)
+        or _named(name, PLANNING_NAMES)
+        or (path.startswith(PLANNING_DIRS) and not _named(name, LOG_NAMES))
+    )
+
+
+def _needs_header(path: str, content: str) -> bool:
+    """H1: say whether the file at ``path`` must start as a valid summary.
+
+    A summary with no header line at all, under any other name, is not noticed.
+    """
+    *folders, name = path.split("/")
+    if not (
+        path.startswith(".dev/implement/")
+        or (path.startswith(".dev/tasks/") and "artifacts" in folders)
+    ) or _is_authored(path, name):
+        return False
+    if "retries" in folders and _CAPTURE_ONLY.fullmatch(name):
+        return True
+    fence = ""
+    for line in content.splitlines():
+        mark = _FENCE.match(line)
+        if fence:  # a quoted header is not a header
+            if mark and mark[1].startswith(fence) and not line[mark.end() :].strip():
+                fence = ""
+        elif mark:
+            fence = mark[1]
+        elif line.startswith(_HEADER_SIGNS):
+            return True
+    return False
+
+
 def is_generated_artifact(path: str, content: str) -> bool:
     """Say whether the file at ``path`` holding ``content`` is a generated artifact."""
     if not path.startswith(".dev/"):
         return False
     *folders, name = path.split("/")
-    if _named(name, SOURCE_NAMES):
-        return False
-    if _named(name, PLANNING_NAMES) or (
-        path.startswith(PLANNING_DIRS) and not _named(name, LOG_NAMES)
-    ):
+    if _is_authored(path, name):
         return False
     if _named(name, GENERATED_NAMES) or content.startswith("diff --git "):
         return True
@@ -141,11 +178,13 @@ def decide(fact: Fact) -> Allow | Refuse:
         return Allow()
     if fact.path.startswith(SPOOL_DIR):
         return Refuse("E4", "1 spool file", "0")
-    if (
-        fact.moved_unchanged
-        or _is_fixture_log(fact.path)
-        or not is_generated_artifact(fact.path, fact.content)
-    ):
+    if fact.moved_unchanged or _is_fixture_log(fact.path):
+        return Allow()
+    if _needs_header(fact.path, fact.content):
+        header = parse_summary_header(fact.content)
+        if isinstance(header, HeaderError):
+            return Refuse("H1", header.reason, "")
+    if not is_generated_artifact(fact.path, fact.content):
         return Allow()
     # Newlines, plus one for an unterminated last line.
     lines = fact.content.count("\n") + (fact.content[-1:] not in ("", "\n"))
@@ -163,6 +202,13 @@ def decide_range(facts: Iterable[Fact]) -> list[Allow | Refuse]:
 
 def refusal_line(path: str, refusal: Refuse) -> str:
     """The one line shown for a refused file; it never carries file content."""
+    if (
+        refusal.rule == "H1"
+    ):  # ``measure`` is the checker's reason, and there is no limit
+        return (
+            f"EVIDENCE-H1: {path} summary header: {refusal.measure}; "
+            "leave this file and report it; never wrap it with --from or a copy"
+        )
     return (
         f"EVIDENCE-{refusal.rule}: {path} {refusal.measure} > {refusal.limit}; "
         "write raw output with 'superclaude evidence capture' and commit the summary"
diff --git a/tests/vcs/test_evidence_policy.py b/tests/vcs/test_evidence_policy.py
index 7969ea935..bd90052b4 100644
--- a/tests/vcs/test_evidence_policy.py
+++ b/tests/vcs/test_evidence_policy.py
@@ -27,6 +27,28 @@ def verdict(evidence, path, content, size=None, **flags):
     return evidence.decide(evidence.Fact(path, content, size, **flags))
 
 
+SHA = "a" * 64
+RAW = f".dev/evidence/owner/run-20261223T000000Z-abcd1234.log sha256={SHA}"
+
+
+def summary(kind="command", code="0", result="pass", complete="yes", first=""):
+    return (
+        f"{first}argv: uv run pytest -q\n"
+        f"exit code: {code}\n"
+        f"result: {result}\n"
+        f"complete: {complete}\n"
+        f"summary: kind={kind} kept=2 of=40 truncated=yes\n"
+        f"raw: {RAW} bytes=900 lines=40 redactions=unknown\n"
+        f"@@ raw 3-4 sha256={SHA}\n"
+        "one\n"
+        "two\n"
+    )
+
+
+NOTE = f"{TASK}/artifacts/t1.md"
+RETRIES = f"{TASK}/artifacts/retries/T1"
+
+
 # rule id -> rows of (path, content, refusing rule or None)
 TABLE = {
     "E4": [
@@ -35,6 +57,32 @@ TABLE = {
         (".dev/evidence/.gitignore", "*\n", "E4"),
         (".dev/evidence-notes.md", "x\n", None),
     ],
+    "H1": [
+        (NOTE, summary(), None),
+        (f"{RETRIES}/attempt-1.md", summary(), None),
+        (NOTE, summary(complete="maybe"), "H1"),
+        (".dev/implement/run-1234/t1.md", summary(complete="maybe"), "H1"),
+        (NOTE, summary().replace("raw: ", "was: "), "H1"),
+        # one sign alone
+        (NOTE, f"raw: {RAW}\n", "H1"),
+        (NOTE, "summary: kind=command\n", "H1"),
+        (NOTE, "@@ raw 1-2\n", "H1"),
+        # only capture writes these names, so a header is always due
+        (f"{RETRIES}/extras-1.md", "text\n", "H1"),
+        (f"{RETRIES}/extras-1-2.md", "text\n", "H1"),
+        (f"{RETRIES}/attempt-1.md", "text\n", "H1"),
+        (f"{RETRIES}/attempt-1.md", LONG, "H1"),  # H1 comes before E1
+        # not checked
+        (NOTE, "LC-1 result: not run\nargv: x\nissue: pending coordinator\n", None),
+        (f"{TASK}/artifacts/old-plan.md", "summary: kind=command\n", None),
+        (NOTE, "# Note\n\n```text\nsummary: kind=command\n@@ raw 1-2\n```\n", None),
+        (NOTE, "````\n```\n@@ raw 1-2\n````\n", None),
+        (NOTE, "```\nx\n```\n@@ raw 1-2\n", "H1"),
+        (NOTE, "```x``` done\n@@ raw 1-2\n", "H1"),  # inline code opens no fence
+        (NOTE, "~~~ a `b`\n@@ raw 1-2\n~~~\n", None),
+        (f"{TASK}/notes.md", "summary: kind=command\n", None),
+        (".dev/issues/1/artifacts/t1.md", "summary: kind=command\n", None),
+    ],
     "E1": [
         (f"{TASK}/artifacts/run.log", LONG, "E1"),
         (f"{TASK}/artifacts/run.log", "x\n", None),
@@ -128,6 +176,10 @@ def test_moves_copies_and_deletions(evidence):
     assert verdict(evidence, old, "", deleted=True) == evidence.Allow()
     spool = ".dev/evidence/o/a.log"
     assert verdict(evidence, spool, "", deleted=True) == evidence.Allow()
+    broken = "summary: kind=command\n"
+    moved = ".dev/tasks/done/pkg/artifacts/t1.md"
+    assert verdict(evidence, moved, broken, moved_unchanged=True) == evidence.Allow()
+    assert verdict(evidence, moved, broken).rule == "H1"
 
 
 def test_decide_range_gives_one_verdict_per_fact_in_order(evidence):
@@ -139,6 +191,14 @@ def test_decide_range_gives_one_verdict_per_fact_in_order(evidence):
     assert evidence.decide_range([]) == []
 
 
+def test_header_refusal_line_names_the_reason_and_forbids_a_repair(evidence):
+    refusal = verdict(evidence, NOTE, "summary: kind=SENTINEL\n")
+    assert evidence.refusal_line(NOTE, refusal) == (
+        f"EVIDENCE-H1: {NOTE} summary header: no-header; leave this file and report "
+        "it; never wrap it with --from or a copy"
+    )
+
+
 def test_refusal_line_has_no_file_content(evidence):
     path = f"{TASK}/run.log"
     refusal = verdict(evidence, path, "SENTINEL\n" * 1001)
@@ -148,24 +208,6 @@ def test_refusal_line_has_no_file_content(evidence):
     )
 
 
-SHA = "a" * 64
-RAW = f".dev/evidence/owner/run-20261223T000000Z-abcd1234.log sha256={SHA}"
-
-
-def summary(kind="command", code="0", result="pass", complete="yes", first=""):
-    return (
-        f"{first}argv: uv run pytest -q\n"
-        f"exit code: {code}\n"
-        f"result: {result}\n"
-        f"complete: {complete}\n"
-        f"summary: kind={kind} kept=2 of=40 truncated=yes\n"
-        f"raw: {RAW} bytes=900 lines=40 redactions=unknown\n"
-        f"@@ raw 3-4 sha256={SHA}\n"
-        "one\n"
-        "two\n"
-    )
-
-
 def test_summary_header_is_read(evidence):
     assert evidence.parse_summary_header(summary()) == {
         "argv": "uv run pytest -q",
diff --git a/tests/vcs/test_stage_plan_bulky_evidence.py b/tests/vcs/test_stage_plan_bulky_evidence.py
index 12f76fe79..9a645767b 100644
--- a/tests/vcs/test_stage_plan_bulky_evidence.py
+++ b/tests/vcs/test_stage_plan_bulky_evidence.py
@@ -94,7 +94,17 @@ def test_bulky_evidence_is_refused(repo, plan, path, content, named):
 def test_a_summary_and_an_elided_prompt_are_planned(repo, plan, named):
     paths = [f"{TASK}/review-input-T1-A1.md", f"{TASK}/t1.md"]
     stage(repo, paths[0], "start sha\n<<slot elided: name=diff lines=5000>>>\n")
-    stage(repo, paths[1], "result: pass\n@@ raw 1-2\nx\ny\n")
+    stage(
+        repo,
+        paths[1],
+        (
+            "argv: uv run pytest -q\nexit code: 0\nresult: pass\ncomplete: yes\n"
+            "summary: kind=pytest kept=2 of=2 truncated=no\n"
+            f"raw: .dev/evidence/pkg/t1.log sha256={'a' * 64} bytes=4 lines=2 "
+            "redactions=0\n"
+            f"@@ raw 1-2 sha256={'a' * 64}\nx\ny\n"
+        ),
+    )
     result = plan(*paths) if named else plan()
     assert result["status"] == "ok", result
     assert result["commit_paths"] == paths
diff --git a/tests/evidence/test_check.py b/tests/evidence/test_check.py
index e0e7b7d99..a881f5ca5 100644
--- a/tests/evidence/test_check.py
+++ b/tests/evidence/test_check.py
@@ -41,6 +41,23 @@ def test_staged_is_the_index_against_head_even_before_the_first_commit(repo):
     _allowed(repo.run("check", "--staged"))  # a deletion
 
 
+def test_a_damaged_summary_header_is_refused_and_a_captured_one_is_not(repo):
+    out = f"{PKG}/artifacts/t1.md"
+    owner = ("--owner", "pkg", "--", "echo", "hello")
+    result = repo.run("capture", "--kind", "command", "--out", out, *owner)
+    assert result.exit_code == 0, result.output
+    repo.git("add", out)
+    _allowed(repo.run("check", "--staged"))
+    path = repo.path / out
+    path.write_text(path.read_text().replace("complete: yes", "complete: maybe"))
+    repo.git("add", out)
+    result = repo.run("check", "--staged")
+    assert result.exit_code == 1, result.output
+    assert result.output.startswith(
+        f"EVIDENCE-H1: {out} summary header: bad-complete-line; "
+    )
+
+
 def test_a_file_added_then_deleted_in_a_range_is_refused(repo):
     base = repo.commit()
     log = repo.write(f"{PKG}/artifacts/t1.log", BIG)
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t1-tracked-files.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t1-tracked-files.md
new file mode 100644
index 000000000..7a2e07c0d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t1-tracked-files.md
@@ -0,0 +1,13 @@
+# Header rule over the tracked files
+
+Revision read: 8fdfc4e955ca71ac043c2c2b5a4b66099d340407
+Rules loaded from this checkout: src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
+Files tracked under .dev/: 56318
+Files the header rule checks: 4
+Files the header rule refuses: 0
+
+Checked files:
+- .dev/tasks/done/TASK-WF-designSpecR1-20261223-034832/artifacts/range-check.md
+- .dev/tasks/done/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T5/attempt-2.md
+- .dev/tasks/done/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T5/attempt-3.md
+- .dev/tasks/done/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T5/attempt-4.md

Codegraph context
index_state: fresh
checked_at: 2026-12-24T19:34:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1701
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols whose file is not in the diff:
- src/superclaude/cli/evidence/cli.py: _refusal (calls policy.Fact, policy.decide, policy.refusal_line)
- src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py and its plugins/ copy: _bulky_lines (calls decide, refusal_line)
- tests/evidence/conftest.py: uses GUARD.decide
- tests/vcs/test_evidence_kinds.py: covers is_generated_artifact

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py b/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
index 09e06fa5c..8dfe6e4cb 100644
--- a/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
+++ b/plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
@@ -24,7 +24,8 @@ RULE_IDS = ("E4", "H1", "E1", "X1")
 # H1: files only ``superclaude evidence capture`` writes, and lines only a summary has.
 _CAPTURE_ONLY = re.compile(r"(?:extras-[0-9]+(?:-[0-9]+)?|attempt-[0-9]+)\.md")
 _HEADER_SIGNS = (f"raw: {SPOOL_DIR}", "summary: kind=", "@@ raw ")
-_FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
+# As in Markdown, a backtick run with a later backtick on its line is inline code.
+_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")
 
 # Planning documents are checked first and win over every generated pattern. The folders
 # do not protect logs.
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
index 09e06fa5c..8dfe6e4cb 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py
@@ -24,7 +24,8 @@ RULE_IDS = ("E4", "H1", "E1", "X1")
 # H1: files only ``superclaude evidence capture`` writes, and lines only a summary has.
 _CAPTURE_ONLY = re.compile(r"(?:extras-[0-9]+(?:-[0-9]+)?|attempt-[0-9]+)\.md")
 _HEADER_SIGNS = (f"raw: {SPOOL_DIR}", "summary: kind=", "@@ raw ")
-_FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
+# As in Markdown, a backtick run with a later backtick on its line is inline code.
+_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")
 
 # Planning documents are checked first and win over every generated pattern. The folders
 # do not protect logs.
diff --git a/tests/vcs/test_evidence_policy.py b/tests/vcs/test_evidence_policy.py
index d9e9f91c0..bd90052b4 100644
--- a/tests/vcs/test_evidence_policy.py
+++ b/tests/vcs/test_evidence_policy.py
@@ -78,6 +78,8 @@ TABLE = {
         (NOTE, "# Note\n\n```text\nsummary: kind=command\n@@ raw 1-2\n```\n", None),
         (NOTE, "````\n```\n@@ raw 1-2\n````\n", None),
         (NOTE, "```\nx\n```\n@@ raw 1-2\n", "H1"),
+        (NOTE, "```x``` done\n@@ raw 1-2\n", "H1"),  # inline code opens no fence
+        (NOTE, "~~~ a `b`\n@@ raw 1-2\n~~~\n", None),
         (f"{TASK}/notes.md", "summary: kind=command\n", None),
         (".dev/issues/1/artifacts/t1.md", "summary: kind=command\n", None),
     ],

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:115 anchor="a file with any line outside a code fence that starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `" chk=n,n,n,y family=fence-detection fix=In both copies, do not treat a backtick run as opening a fence when the rest of that line contains another backtick, and add a refused row to the H1 table in tests/vcs/test_evidence_policy.py covers="otherwise: a file with any line outside a code fence that starts with" first=A1 origin=new: A line that begins with inline code written in three backticks (for example ```` ```x``` done ````) is read as the start of a code block, although Markdown does not treat it as one. Every later line is then skipped, so a damaged summary header after it is allowed. I confirmed this by loading this checkout's rule: an artifacts file holding that line followed by `@@ raw 1-2` returns Allow.

Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:28, 110-117
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:28, 110-117
tests/vcs/test_evidence_policy.py:81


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
