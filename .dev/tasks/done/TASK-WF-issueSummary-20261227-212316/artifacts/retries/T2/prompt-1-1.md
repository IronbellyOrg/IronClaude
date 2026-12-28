9e6c2b6cc7406a769a4ceb201403f79b16b14342
Review one task for spec compliance.

Task brief: task T2; AC ids T2.AC1.. number the Acceptance criteria bullets in order
## Task 2: Fail on unreadable files and catch the missed redefinitions

In `src/superclaude/tools/arch_lint.py`. Statement C-0846: `scan_file` returns no violation when a file cannot be read, decoded or parsed. Return one violation instead (catching `OSError`, `UnicodeDecodeError`, `SyntaxError` and `ValueError`), with a message that says the file could not be checked, not that a constant was redefined; `main` then exits 1. Statement C-0847: also flag a `def` or `async def` named like a canonical name, a canonical name anywhere inside a tuple, list or starred assignment target, and a string literal equal to a `ROADMAP_ENTITY_ID_FAMILIES` body, keeping the docstring skip and the opt-out marker for the new cases. Update the module docstring to match. Add the tests to `tests/contracts/test_arch_lint.py`.

Covers: REQ-1776002

Acceptance criteria:
- A file with a syntax error and a file that is not UTF-8 each give a violation and exit code 1; `scan_file` on a missing path gives one violation (R1:F2).
- A `def`, an `async def` and tuple, list and starred targets with a canonical name (R1:F2), and an entity-family literal, are each flagged; with the opt-out marker they are not.
- The new tests that expect a violation fail before the change, all new tests pass after it (R1:F3), and every existing test in the file still passes.
- `uv run pytest tests/contracts/test_arch_lint.py -q` and `make lint-architecture` pass with Check 11 green and the Makefile unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/tools/arch_lint.py:251
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 4, the last one. Parts 1, 2 and 3 merged as pull requests 2035, 2042 and 2050.
- No guard or check is removed or made weaker: Makefile Check 11, every arch_lint rule and the `arch-lint: allow-duplicate` opt-out keep working, and no check is narrowed.
- Nothing under `src/superclaude/execution/` changes; its removal waits for the owner.
- No file is removed, moved or merged, and no name in `superclaude.contracts.__all__` changes.
- The pull request names issue 1776 with `Refs`, not `Fixes`, because statements C-1221, C-1222 and C-0870 stay open.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

Explicit task instructions from the coordinator, applying on top of the plan:
Coordinator additions with the approval of 2026-12-27 (wording only, plan unchanged):

- Correct the arch_lint name list and state its real scan scope (task 2).
- Give the new literal rule a message naming the roadmap entity patterns, and assert the "could not be checked" message in a test (task 2).
- Fill in the commit before opening the pull request (task 4).
- Carry part 3's sentence that explains the kept constant list (task 4).

Start sha: 9e6c2b6cc7406a769a4ceb201403f79b16b14342
Diff against the start snapshot: 
diff --git a/src/superclaude/tools/arch_lint.py b/src/superclaude/tools/arch_lint.py
index 8de0a87887..9331a49cac 100644
--- a/src/superclaude/tools/arch_lint.py
+++ b/src/superclaude/tools/arch_lint.py
@@ -8,20 +8,23 @@ This walker:
 
 1. Imports :mod:`superclaude.contracts` to learn the canonical constant
    names (``__all__`` membership: ``ID_PATTERNS``, ``CONVERGENCE_THRESHOLDS``,
-   ``GATE_FIELD_NAMES``, ``THRESHOLDS``, ``RETURN_CONTRACTS``,
-   ``AdversarialReturn``, ``UnaddressedInvariant``) and the verbatim
-   regex/string values they own.
-2. Walks the AST of every ``.py`` file under one or more scan paths.
-3. Flags every ``ast.Assign`` / ``ast.AnnAssign`` whose LHS targets a name
-   in the contract constant set, when the file is NOT the contracts module.
-4. Flags every ``ast.Constant`` (string literal) whose value matches an
-   ID-pattern body string from :data:`ID_PATTERNS`, when the surrounding
-   line does not carry the opt-out marker
-   ``# arch-lint: allow-duplicate <reason>``.
-5. Flags every ``ast.ClassDef`` whose ``name`` matches a canonical
-   class name (e.g. ``AdversarialReturn``, ``UnaddressedInvariant``),
-   when the file is NOT the contracts module. Added in R1.1 Step 6.3 to
-   prevent dataclass shadowing of the SoT return-contract types.
+   ``GATE_FIELD_NAMES``, ``THRESHOLDS``, ``UnaddressedInvariant``,
+   ``AdversarialReturn``, ``RETURN_CONTRACTS``,
+   ``ROADMAP_ENTITY_ID_FAMILIES``, ``TOOL_WRITE_ROADMAP_ID_FAMILIES``,
+   ``roadmap_ids_pattern``) and the ID-pattern bodies they own.
+2. Walks the AST of every ``.py`` file under the scan paths it is given, and
+   nothing else: ``make lint-architecture`` gives it
+   ``src/superclaude/cli/`` only.
+3. Flags every ``ast.Assign`` / ``ast.AnnAssign`` that binds a canonical name,
+   also inside a tuple, list or starred target.
+4. Flags every string literal equal to an ID-pattern body of
+   :data:`ID_PATTERNS` or :data:`ROADMAP_ENTITY_ID_FAMILIES`, except a
+   docstring.
+5. Flags every class, ``def`` or ``async def`` named like a canonical name.
+6. Reports a file it cannot read, decode or parse as a violation.
+
+The contracts module itself is skipped. Rules 3 to 5 are silenced by the
+opt-out marker ``# arch-lint: allow-duplicate <reason>`` on the reported line.
 
 Usage::
 
@@ -36,8 +39,9 @@ Exit codes:
 
 The walker emits single-line errors of the form::
 
-    <file>:<line>: arch-lint: duplicate constant '<name>' redefined here \\
+    <file>:<line>: arch-lint: <kind> '<name>' redefined here \\
       (canonical in src/superclaude/contracts/__init__.py)
+    <file>:<line>: arch-lint: file could not be checked: <reason>
 
 so editors and CI surfaces (GitHub Actions annotations) can render them
 inline.
@@ -64,12 +68,19 @@ class Violation:
 
     path: Path
     lineno: int
-    kind: str  # "name-rebind" | "literal-duplicate" | "class-redef"
+    # "name-rebind" | "literal-duplicate" | "class-redef" | "function-redef"
+    # | "unchecked"
+    kind: str
     name: str
     detail: str
 
     def format(self) -> str:
         """Render a single-line message for CI / editor annotation."""
+        if self.kind == "unchecked":
+            return (
+                f"{self.path}:{self.lineno}: arch-lint: "
+                f"file could not be checked: {self.detail}"
+            )
         return (
             f"{self.path}:{self.lineno}: arch-lint: "
             f"{self.kind} '{self.name}' redefined here "
@@ -87,7 +98,8 @@ def _load_canonical_constants() -> tuple[set[str], set[str]]:
     module = importlib.import_module(_CANONICAL_MODULE)
     canonical_names: set[str] = set(getattr(module, "__all__", []))
     id_patterns: dict[str, str] = getattr(module, "ID_PATTERNS", {})
-    canonical_pattern_bodies: set[str] = set(id_patterns.values())
+    entity_patterns: dict[str, str] = getattr(module, "ROADMAP_ENTITY_ID_FAMILIES", {})
+    canonical_pattern_bodies = {*id_patterns.values(), *entity_patterns.values()}
     return canonical_names, canonical_pattern_bodies
 
 
@@ -113,6 +125,37 @@ def _is_canonical_file(path: Path) -> bool:
     return path.resolve().match(str(_CANONICAL_RELPATH))
 
 
+def _pattern_owner(body: str) -> str:
+    """Name the contracts constant that owns a pattern body."""
+    module = importlib.import_module(_CANONICAL_MODULE)
+    if body in getattr(module, "ROADMAP_ENTITY_ID_FAMILIES", {}).values():
+        return "ROADMAP_ENTITY_ID_FAMILIES"
+    return "ID_PATTERNS"
+
+
+def _bound_names(target: ast.expr) -> Iterable[str]:
+    """Yield every plain name an assignment target binds."""
+    if isinstance(target, ast.Name):
+        yield target.id
+    elif isinstance(target, (ast.Tuple, ast.List)):
+        for element in target.elts:
+            yield from _bound_names(element)
+    elif isinstance(target, ast.Starred):
+        yield from _bound_names(target.value)
+
+
+def _unchecked(path: Path, error: Exception) -> list[Violation]:
+    return [
+        Violation(
+            path=path,
+            lineno=getattr(error, "lineno", None) or 1,
+            kind="unchecked",
+            name="",
+            detail=f"{type(error).__name__}: {getattr(error, 'msg', None) or error}",
+        )
+    ]
+
+
 def scan_file(
     path: Path,
     canonical_names: set[str],
@@ -121,22 +164,25 @@ def scan_file(
     """Scan a single Python file for contract-constant violations.
 
     Returns a list of :class:`Violation` instances; empty if the file is
-    clean. The canonical contracts file is skipped (it owns the constants).
+    clean. A file that cannot be read, decoded or parsed gives one
+    ``unchecked`` violation. The canonical contracts file is skipped (it owns
+    the constants).
     """
     if _is_canonical_file(path):
         return []
 
     try:
-        source = path.read_text(encoding="utf-8")
-    except (OSError, UnicodeDecodeError):
-        return []
+        # utf-8-sig: a byte order mark is valid Python, not an unparsable file
+        source = path.read_text(encoding="utf-8-sig")
+    except (OSError, UnicodeDecodeError) as error:
+        return _unchecked(path, error)
 
     source_lines = source.splitlines()
 
     try:
         tree = ast.parse(source, filename=str(path))
-    except SyntaxError:
-        return []
+    except (SyntaxError, ValueError) as error:
+        return _unchecked(path, error)
 
     # R3: precompute the id()-set of docstring Constant nodes so Rule 2 does not
     # flag a docstring whose entire value happens to equal a canonical ID-pattern
@@ -168,8 +214,8 @@ def scan_file(
                 targets = list(node.targets)
             else:
                 targets = [node.target]
-            for tgt in targets:
-                if isinstance(tgt, ast.Name) and tgt.id in canonical_names:
+            for name in (n for tgt in targets for n in _bound_names(tgt)):
+                if name in canonical_names:
                     if _line_has_allow_marker(source_lines, node.lineno):
                         continue
                     violations.append(
@@ -177,7 +223,7 @@ def scan_file(
                             path=path,
                             lineno=node.lineno,
                             kind="name-rebind",
-                            name=tgt.id,
+                            name=name,
                             detail=(
                                 "constant owned by superclaude.contracts; "
                                 "import instead of redefine"
@@ -202,26 +248,29 @@ def scan_file(
                         name=node.value,
                         detail=(
                             "ID-pattern body owned by "
-                            "superclaude.contracts.ID_PATTERNS; "
+                            f"superclaude.contracts.{_pattern_owner(node.value)}; "
                             "import the body instead of inlining the literal"
                         ),
                     )
                 )
 
-        # Rule 3 (R1.1 Step 6.3): class definition shadowing a canonical name.
-        # Prevents `class AdversarialReturn: ...` outside the contracts module
-        # from evading the name-rebind rule (ClassDef is not Assign/AnnAssign).
-        if isinstance(node, ast.ClassDef) and node.name in canonical_names:
+        # Rule 3 (R1.1 Step 6.3): a class or function shadowing a canonical name.
+        # Neither is an Assign/AnnAssign, so the name-rebind rule misses both.
+        if (
+            isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
+            and node.name in canonical_names
+        ):
             if _line_has_allow_marker(source_lines, node.lineno):
                 continue
+            is_class = isinstance(node, ast.ClassDef)
             violations.append(
                 Violation(
                     path=path,
                     lineno=node.lineno,
-                    kind="class-redef",
+                    kind="class-redef" if is_class else "function-redef",
                     name=node.name,
                     detail=(
-                        "dataclass owned by superclaude.contracts; "
+                        "name owned by superclaude.contracts; "
                         "import instead of redefine"
                     ),
                 )
@@ -255,8 +304,8 @@ def main(argv: list[str] | None = None) -> int:
         prog="superclaude.tools.arch_lint",
         description=(
             "Contract #5 + #8 anti-duplication walker. "
-            "Fails CI if any module redefines a constant the "
-            "superclaude.contracts registry owns."
+            "Fails on a scanned file that redefines a constant the "
+            "superclaude.contracts registry owns, or that cannot be checked."
         ),
     )
     parser.add_argument(
diff --git a/tests/contracts/test_arch_lint.py b/tests/contracts/test_arch_lint.py
index cf1921e67f..ddc038d9a1 100644
--- a/tests/contracts/test_arch_lint.py
+++ b/tests/contracts/test_arch_lint.py
@@ -14,7 +14,7 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.contracts import ID_PATTERNS
+from superclaude.contracts import ID_PATTERNS, ROADMAP_ENTITY_ID_FAMILIES
 from superclaude.tools.arch_lint import (
     _CANONICAL_RELPATH,
     Violation,
@@ -287,3 +287,76 @@ def test_violation_dataclass_is_hashable() -> None:
     )
     assert hash(v1) == hash(v2)
     assert {v1, v2} == {v1}
+
+
+@pytest.mark.parametrize(
+    "content",
+    [b"def broken(:\n", b"x = '\xff\xfe'\n", b"x = 1\x00\n", None],
+    ids=["syntax", "not-utf8", "null-byte", "missing"],
+)
+def test_a_file_that_cannot_be_checked_is_a_violation(
+    tmp_path: Path, content: bytes | None
+) -> None:
+    f = tmp_path / "unreadable.py"
+    if content is not None:
+        f.write_bytes(content)
+    violations = scan_file(f, _CANONICAL_NAMES, _CANONICAL_PATTERN_BODIES)
+    assert [v.kind for v in violations] == ["unchecked"]
+    message = violations[0].format()
+    assert "could not be checked" in message
+    assert "redefined" not in message
+
+
+def test_main_fails_on_a_file_that_cannot_be_checked(tmp_path: Path, capsys) -> None:
+    (tmp_path / "broken.py").write_text("def broken(:\n", encoding="utf-8")
+    assert main(["--scan-paths", str(tmp_path)]) == 1
+    assert "could not be checked" in capsys.readouterr().out
+
+
+def test_a_byte_order_mark_is_still_checked(tmp_path: Path) -> None:
+    f = tmp_path / "bom.py"
+    f.write_text("x = 1\n", encoding="utf-8-sig")
+    assert scan_file(f, _CANONICAL_NAMES, _CANONICAL_PATTERN_BODIES) == []
+
+
+_REDEFINITIONS = [
+    "def ID_PATTERNS():{marker}\n    pass\n",
+    "async def THRESHOLDS():{marker}\n    pass\n",
+    "ID_PATTERNS, other = 1, 2{marker}\n",
+    "[other, THRESHOLDS] = 1, 2{marker}\n",
+    "first, *GATE_FIELD_NAMES = 1, 2{marker}\n",
+    "(a, (ID_PATTERNS, b)) = 1, (2, 3){marker}\n",
+]
+
+
+@pytest.mark.parametrize("source", _REDEFINITIONS)
+def test_functions_and_unpacked_targets_are_redefinitions(
+    tmp_path: Path, source: str
+) -> None:
+    f = tmp_path / "redefine.py"
+    f.write_text(source.format(marker=""), encoding="utf-8")
+    violations = scan_file(f, _CANONICAL_NAMES, _CANONICAL_PATTERN_BODIES)
+    assert len(violations) == 1 and violations[0].name in _CANONICAL_NAMES
+
+    f.write_text(
+        source.format(marker="  # arch-lint: allow-duplicate test-fixture"),
+        encoding="utf-8",
+    )
+    assert scan_file(f, _CANONICAL_NAMES, _CANONICAL_PATTERN_BODIES) == []
+
+
+def test_an_entity_family_literal_is_flagged_and_names_its_owner(
+    tmp_path: Path,
+) -> None:
+    body = ROADMAP_ENTITY_ID_FAMILIES["COMP"]
+    f = tmp_path / "entity.py"
+    f.write_text(f"PATTERN = {body!r}\n", encoding="utf-8")
+    violations = check_paths(_CANONICAL_RELPATH, [f])
+    assert [v.kind for v in violations] == ["literal-duplicate"]
+    assert "ROADMAP_ENTITY_ID_FAMILIES" in violations[0].format()
+
+    f.write_text(
+        f"PATTERN = {body!r}  # arch-lint: allow-duplicate test-fixture\n",
+        encoding="utf-8",
+    )
+    assert check_paths(_CANONICAL_RELPATH, [f]) == []

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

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
