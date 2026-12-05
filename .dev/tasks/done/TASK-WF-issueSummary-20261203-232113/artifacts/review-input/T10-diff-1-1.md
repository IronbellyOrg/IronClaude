diff --git a/.github/CODEOWNERS b/.github/CODEOWNERS
new file mode 100644
index 000000000..07953026b
--- /dev/null
+++ b/.github/CODEOWNERS
@@ -0,0 +1,3 @@
+# A change to an issue-watcher approvers list, or to this file, needs the code owner's review (issue 900).
+/.github/issue-watch-approvers/ @ironbelly
+/.github/CODEOWNERS @ironbelly

diff --git a/.github/issue-watch-approvers/IronClaude.txt b/.github/issue-watch-approvers/IronClaude.txt
new file mode 100644
index 000000000..a65cc320f
--- /dev/null
+++ b/.github/issue-watch-approvers/IronClaude.txt
@@ -0,0 +1,4 @@
+# Approvers of the IronClaude issue watcher: one GitHub account id per line (issue 900).
+193966884
+254764696
+7361222

diff --git a/.github/issue-watch-approvers/Coder.txt b/.github/issue-watch-approvers/Coder.txt
new file mode 100644
index 000000000..0150f842e
--- /dev/null
+++ b/.github/issue-watch-approvers/Coder.txt
@@ -0,0 +1,3 @@
+# Approvers of the Coder issue watcher: one GitHub account id per line (issue 900).
+193966884
+7361222

diff --git a/tests/issue_watch/test_approvers_repo_files.py b/tests/issue_watch/test_approvers_repo_files.py
new file mode 100644
index 000000000..aa60d921d
--- /dev/null
+++ b/tests/issue_watch/test_approvers_repo_files.py
@@ -0,0 +1,90 @@
+"""Issue 900, Task 10: the approvers lists and CODEOWNERS that live in this repository.
+
+The watcher reads ``.github/issue-watch-approvers/<project>.txt`` from the trusted branch;
+``.github/CODEOWNERS`` makes a change to that folder, and to CODEOWNERS itself, need the code
+owner's review. The helpers below judge a text, so the tests can show that they fail on a
+bad list line or a missing CODEOWNERS line as well as pass on the real files.
+"""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.issue_watch import cycle
+
+ROOT = Path(__file__).resolve().parents[2]
+LIST_DIR = ROOT / ".github" / "issue-watch-approvers"
+CODEOWNERS = ROOT / ".github" / "CODEOWNERS"
+
+EXPECTED = {
+    "IronClaude.txt": frozenset({193966884, 254764696, 7361222}),
+    "Coder.txt": frozenset({193966884, 7361222}),
+}
+OWNER_LINES = (
+    "/.github/issue-watch-approvers/ @ironbelly",  # the list folder
+    "/.github/CODEOWNERS @ironbelly",  # CODEOWNERS itself
+)
+
+
+def list_problems(data: bytes, expected: frozenset[int]) -> list[str]:
+    """What is wrong with the list file ``data``: bad text, or ids other than ``expected``."""
+    try:
+        ids = cycle.parse_approvers(data)
+    except cycle.ConfigError as exc:
+        return [f"{exc.reason}: {exc.detail}"]
+    return (
+        [] if ids == expected else [f"ids {sorted(ids)} differ from {sorted(expected)}"]
+    )
+
+
+def codeowners_problems(text: str) -> list[str]:
+    """The owner lines that ``text`` lacks; comment and blank lines are ignored."""
+    lines = {ln.strip() for ln in text.splitlines() if ln.strip() and ln[0] != "#"}
+    return [f"missing line: {want}" for want in OWNER_LINES if want not in lines]
+
+
+def test_the_folder_holds_exactly_the_two_lists__issue900() -> None:
+    assert sorted(p.name for p in LIST_DIR.iterdir()) == sorted(EXPECTED)
+
+
+@pytest.mark.parametrize("name", sorted(EXPECTED))
+def test_each_list_parses_to_its_expected_ids__issue900(name: str) -> None:
+    data = (LIST_DIR / name).read_bytes()
+    assert list_problems(data, EXPECTED[name]) == []
+
+
+@pytest.mark.parametrize("name", sorted(EXPECTED))
+def test_each_list_is_one_header_line_then_one_id_per_line__issue900(name: str) -> None:
+    lines = (LIST_DIR / name).read_text(encoding="utf-8").splitlines()
+    assert lines[0].startswith("#")
+    assert all(ln.isdigit() for ln in lines[1:]) and len(lines) - 1 == len(
+        EXPECTED[name]
+    )
+
+
+def test_the_owner_account_is_in_both_lists__issue900() -> None:
+    assert all(7361222 in ids for ids in EXPECTED.values())
+
+
+@pytest.mark.parametrize("name", sorted(EXPECTED))
+def test_a_line_that_is_not_an_account_id_fails_the_check__issue900(name: str) -> None:
+    data = (LIST_DIR / name).read_bytes()
+    for bad in (b"octocat\n", b"12 34\n", b"0123\n"):
+        assert list_problems(data + bad, EXPECTED[name]), bad
+    assert list_problems(data + b"99\n", EXPECTED[name])  # a stray id fails too
+
+
+def test_codeowners_names_the_list_folder_and_itself__issue900() -> None:
+    assert codeowners_problems(CODEOWNERS.read_text(encoding="utf-8")) == []
+
+
+@pytest.mark.parametrize("dropped", OWNER_LINES)
+def test_removing_either_codeowners_line_fails_the_check__issue900(
+    dropped: str,
+) -> None:
+    text = CODEOWNERS.read_text(encoding="utf-8")
+    kept = "\n".join(ln for ln in text.splitlines() if ln.strip() != dropped)
+    assert codeowners_problems(kept) == [f"missing line: {dropped}"]
+    assert codeowners_problems("") != []


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
All four files are new, so no existing code depends on them yet. Later dependents named by the plan: the generator (Task 9, already done) builds the path `.github/issue-watch-approvers/<name>.txt` for these two project names and reads it from the integration branch after merge; the ruleset change and the migration runbook (Tasks 11 and 12) rely on CODEOWNERS. The tests use cycle.parse_approvers (Task 2) only. tests/issue_watch/test_module_boundaries.py is unaffected (the test imports only cycle).
