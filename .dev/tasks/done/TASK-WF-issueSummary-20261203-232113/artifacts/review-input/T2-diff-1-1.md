diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 47af2574a..7ba340597 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -335,16 +335,12 @@ def _approvers_invalid(detail: str) -> ConfigError:
     return ConfigError("approvers_invalid", detail)
 
 
-def validate_approvers(
-    path: str | os.PathLike[str], *, allow_empty: bool = False
-) -> frozenset[int]:
-    """Return the approver account ids in ``path`` (design 4.2, FR-027).
+def _read_checked_file(path: str | os.PathLike[str]) -> bytes:
+    """Return up to ``_APPROVERS_MAX_BYTES + 1`` bytes of a checked approvers file.
 
     The file must be a regular file (a symlink is refused), owned by the
-    effective UID, not group- or other-writable, and hold at least one id unless
-    ``allow_empty`` (set when ``approver_roles`` is on). Blank
-    lines and lines starting with ``#`` are ignored; any other line must be a
-    decimal id. Any failure is ``ConfigError("approvers_invalid")``.
+    effective UID and not group- or other-writable. Any failure is
+    ``ConfigError("approvers_invalid")``.
     """
     try:
         st = os.lstat(path)
@@ -383,11 +379,28 @@ def validate_approvers(
                 )
             with os.fdopen(fd, "rb", closefd=False) as handle:
                 data = handle.read(_APPROVERS_MAX_BYTES + 1)
-            text = data.decode("utf-8")
         except (OSError, ValueError):
             raise _approvers_invalid(unreadable) from None
     finally:
         os.close(fd)
+    return data
+
+
+def parse_approvers(data: bytes, *, allow_empty: bool = False) -> frozenset[int]:
+    """Return the approver account ids in ``data`` (design 4.2, FR-027).
+
+    ``data`` must be UTF-8 text of at most ``_APPROVERS_MAX_BYTES`` bytes and hold
+    at least one id unless ``allow_empty`` (set when ``approver_roles`` is on).
+    Blank lines and lines starting with ``#`` are ignored; any other line must be
+    a decimal id. Any failure is ``ConfigError("approvers_invalid")`` with a fixed
+    detail that never quotes the input.
+    """
+    try:
+        text = data.decode("utf-8")
+    except ValueError:
+        raise _approvers_invalid(
+            "the approvers file cannot be read as UTF-8 text"
+        ) from None
     if len(data) > _APPROVERS_MAX_BYTES:
         raise _approvers_invalid("the approvers file is too large")
     ids: set[int] = set()
@@ -404,6 +417,13 @@ def validate_approvers(
     return frozenset(ids)
 
 
+def validate_approvers(
+    path: str | os.PathLike[str], *, allow_empty: bool = False
+) -> frozenset[int]:
+    """Return the approver account ids in the file at ``path`` (design 4.2, FR-027)."""
+    return parse_approvers(_read_checked_file(path), allow_empty=allow_empty)
+
+
 def approvers_summary(
     path: str | os.PathLike[str], *, allow_empty: bool = False
 ) -> tuple[str, int]:

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 52f778fbe..5e9962691 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -758,6 +758,51 @@ def test_validate_approvers_error_detail_never_echoes_the_content__fr027(tmp_pat
     assert "SECRET-LOGIN" not in str(error)
 
 
+# parse_approvers: the text half of validate_approvers (issue 900, Task 2)
+
+
+def test_parse_approvers_reads_ids__issue900():
+    result = cycle.parse_approvers(b"1001\n2002\n3003\n")
+    assert type(result) is frozenset
+    assert result == frozenset({1001, 2002, 3003})
+
+
+def test_parse_approvers_skips_blank_and_comment_lines__issue900():
+    data = b"# header\n\n1001\n   \n#2002\n3003\n"
+    assert cycle.parse_approvers(data) == frozenset({1001, 3003})
+
+
+def test_parse_approvers_rejects_a_line_that_is_not_an_id__issue900():
+    _expect(
+        "approvers_invalid", "not an account id", cycle.parse_approvers, b"1\nbob\n"
+    )
+
+
+def test_parse_approvers_zero_ids_depends_on_allow_empty__issue900():
+    _expect("approvers_invalid", "no account id", cycle.parse_approvers, b"# only\n")
+    assert cycle.parse_approvers(b"# only\n", allow_empty=True) == frozenset()
+
+
+def test_parse_approvers_more_than_one_mib_is_refused__issue900():
+    _expect(
+        "approvers_invalid",
+        "too large",
+        cycle.parse_approvers,
+        b"1\n" * (512 * 1024) + b"\n",
+    )
+
+
+def test_parse_approvers_invalid_utf8_is_refused__issue900():
+    _expect("approvers_invalid", "UTF-8", cycle.parse_approvers, b"1001\n\xff\xfe\n")
+
+
+def test_parse_approvers_detail_never_holds_input_text__issue900():
+    for data in (b"SECRET-LOGIN\n", b"1\n\xffSECRET-LOGIN\n"):
+        error = _expect("approvers_invalid", "", cycle.parse_approvers, data)
+        assert "SECRET-LOGIN" not in error.detail
+        assert "SECRET-LOGIN" not in str(error)
+
+
 def _before_first_open(monkeypatch, action):
     """Run ``action`` just before the first ``os.open`` of the code under test.
 


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
src/superclaude/cli/issue_watch/generate.py:16:The result is checked with ``cycle.load_config`` and ``cycle.validate_approvers`` before it is
src/superclaude/cli/issue_watch/generate.py:250:        cycle.validate_approvers(approvers_path, allow_empty=True)
src/superclaude/cli/issue_watch/cycle.py:431:    count = len(validate_approvers(path, allow_empty=allow_empty))
src/superclaude/cli/issue_watch/cycle.py:442:    return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)
src/superclaude/cli/issue_pipeline/cli.py:583:    static_ids = cycle.validate_approvers(
src/superclaude/cli/issue_pipeline/cli.py:836:    approvers = cycle.validate_approvers(
