9e8ed4015e62577c941e2ad3ca16bcf49515294e
Review one task for spec compliance.

Task brief: ## Task 2: Find the constants block in one place

In `estimate_lookup.py` add one function that pairs fence lines as `_fenced_blocks` does (indented fences included) and returns the positions of the blocks whose body parses as a JSON object holding the key `estimate_constants`. `read_registry_path`, `_constants_span` (and through it `definitions_hash` and `load_constants`) and `estimate_filter.registry_from_constants` use it; each still requires exactly one block. Only `read_registry_path`, `registry_from_constants` and `load_constants` require an object value; the hash does not (F1, C-0859). The package table builder keeps its own rule for the hash; say so in the docstring of `definitions_hash`.

Acceptance criteria:
- With a second fenced example that only mentions the word, `apply`, `classify` and the filter all find the same block; the test fails without the change.
- With two real blocks, or none, each caller answers as before.
- The definitions hash of the shipped `refs/estimate.md` is unchanged, and `uv run pytest tests/skills -q -k issue_estimate` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:810


AC ids in order:
T2.AC1: With a second fenced example that only mentions the word, `apply`, `classify` and the filter all find the same block; the test fails without the change.
T2.AC2: With two real blocks, or none, each caller answers as before.
T2.AC3: The definitions hash of the shipped `refs/estimate.md` is unchanged, and `uv run pytest tests/skills -q -k issue_estimate` passes.
T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:810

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


Start sha: 9e8ed4015e62577c941e2ad3ca16bcf49515294e
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
index de28a291c2..03fa5282ef 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
@@ -114,6 +114,7 @@ from pathlib import Path
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
 import atomic_file  # noqa: E402
+from estimate_lookup import constants_spans  # noqa: E402
 
 MASK_TEXT = "[masked line]"
 CLAIM_MARKER = "<!-- sc:issue:claim -->"
@@ -454,9 +455,6 @@ def default_definitions() -> Path:
     return Path(__file__).resolve().parent.parent / "refs" / "estimate.md"
 
 
-_FENCED_BLOCK = re.compile(r"^```[A-Za-z]*\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)
-
-
 def registry_from_constants(definitions: Path, root: Path) -> str | None:
     """The registry file named by the ``registry_path`` of the constants block, in ``root``.
 
@@ -467,15 +465,9 @@ def registry_from_constants(definitions: Path, root: Path) -> str | None:
         text = Path(definitions).read_text(encoding="utf-8")
     except (OSError, ValueError):
         return None
-    blocks = []
-    for match in _FENCED_BLOCK.finditer(text):
-        try:
-            data = json.loads(match.group(1))
-        except ValueError:
-            continue
-        if isinstance(data, dict) and isinstance(data.get("estimate_constants"), dict):
-            blocks.append(data["estimate_constants"])
-    path = blocks[0].get("registry_path") if len(blocks) == 1 else None
+    blocks = [value for _, value in constants_spans(text.splitlines(keepends=True))]
+    one = len(blocks) == 1 and isinstance(blocks[0], dict)
+    path = blocks[0].get("registry_path") if one else None
     if not isinstance(path, str) or not path.strip():
         return None
     registry = root / path
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 2a589c01b7..a63c492135 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -148,10 +148,9 @@ only file written, and ``result.json`` when ``--out`` is given.
     from ``registry_sha256``, or the file cannot be read) or ``definitions
     changed since table <date>`` (the hash of ``--constants`` with its constants
     block removed differs from ``definitions_sha256``, or cannot be computed).
-    The definitions rule is the one of ``definitions_hash`` in the package table
-    builder, copied exactly: remove the fenced block that holds
-    ``estimate_constants`` from its opening fence line to its closing fence line,
-    both included, and hash the rest as UTF-8. Editing an owner value inside the
+    The definitions rule is ``definitions_hash`` of this script: remove the
+    constants block (``constants_spans``) from its opening fence line to its
+    closing fence line, both included, and hash the rest as UTF-8. Editing an owner value inside the
     block therefore never changes the hash. Nothing in the table is trusted
     beyond these checks: a figure that is not well formed is ``invalid`` too.
 
@@ -319,7 +318,6 @@ MIN_ENTRIES_FOR_COMPLEX = 2
 FLAG_LABELS = ("security", "data-migration")
 REQUIRED_IGNORE = (".dev/", ".claude/")
 ENTRY_FIELDS = ("name", "capability", "boundary")
-_FENCED_BLOCK = re.compile(r"^```[A-Za-z]*\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)
 _DEFAULT_CONSTANTS = Path(__file__).resolve().parent.parent / "refs" / "estimate.md"
 
 
@@ -568,14 +566,7 @@ def read_registry_path(constants_file: str) -> tuple[str | None, str | None]:
         text = Path(constants_file).read_text(encoding="utf-8")
     except (OSError, UnicodeDecodeError) as exc:
         return None, f"unreadable constants file {constants_file}: {exc}"
-    blocks = []
-    for match in _FENCED_BLOCK.finditer(text):
-        try:
-            data = json.loads(match.group(1))
-        except ValueError:
-            continue
-        if isinstance(data, dict) and "estimate_constants" in data:
-            blocks.append(data["estimate_constants"])
+    blocks = [value for _, value in constants_spans(text.splitlines(keepends=True))]
     if len(blocks) != 1 or not isinstance(blocks[0], dict):
         return None, f"{constants_file} has {len(blocks)} estimate_constants blocks"
     path = blocks[0].get("registry_path")
@@ -807,22 +798,37 @@ def _fenced_blocks(lines: list[str]) -> list[tuple[int, int]]:
     return blocks
 
 
+def constants_spans(lines: list[str]) -> list[tuple[tuple[int, int], object]]:
+    """``((opening, closing fence line), value)`` of each constants block.
+
+    A constants block is a fenced block whose body parses as a JSON object holding
+    ``estimate_constants``. The one finder of this script and of
+    ``estimate_filter``; a block that only mentions the word is not one.
+    """
+    found = []
+    for first, last in _fenced_blocks(lines):
+        try:
+            data = json.loads("".join(lines[first + 1 : last]))
+        except ValueError:
+            continue
+        if isinstance(data, dict) and CONSTANTS_KEY in data:
+            found.append(((first, last), data[CONSTANTS_KEY]))
+    return found
+
+
 def _constants_span(lines: list[str]) -> tuple[int, int] | None:
-    hits = [
-        b
-        for b in _fenced_blocks(lines)
-        if any(CONSTANTS_KEY in line for line in lines[b[0] : b[1]])
-    ]
-    return hits[0] if len(hits) == 1 else None
+    hits = constants_spans(lines)
+    return hits[0][0] if len(hits) == 1 else None
 
 
 def definitions_hash(text: str) -> str | None:
     """SHA-256 (hex) of ``text`` without its ``estimate_constants`` block.
 
-    The rule of the package table builder, copied exactly: the lines from the
-    opening fence line to the closing fence line of the one block that holds
-    ``estimate_constants`` are removed, the rest is hashed as UTF-8. ``None``
-    when the text has no such block or more than one.
+    The lines from the opening fence line to the closing fence line of the one
+    constants block (``constants_spans``) are removed, the rest is hashed as
+    UTF-8. ``None`` when the text has no such block or more than one. The
+    package table builder keeps its own rule: it takes the one fenced block
+    that mentions ``estimate_constants``, whether or not that block parses.
     """
     lines = text.splitlines(keepends=True)
     span = _constants_span(lines)
diff --git a/tests/skills/test_issue_estimate_filter.py b/tests/skills/test_issue_estimate_filter.py
index a46d90261f..5ea719f68a 100644
--- a/tests/skills/test_issue_estimate_filter.py
+++ b/tests/skills/test_issue_estimate_filter.py
@@ -1057,3 +1057,27 @@ def test_issue_text_cannot_add_a_scout_section(box):
     assert headings.count("## Commits") == 1
     assert "### Commits" not in headings
     assert text.count("\\## Merged pull requests") == 2
+
+
+def test_a_block_that_only_mentions_the_word_is_not_a_constants_block(tmp_path):
+    lookup = sys.modules["estimate_lookup"]
+    (tmp_path / "registry.json").write_text("{}")
+    constants = json.dumps({"estimate_constants": {"registry_path": "registry.json"}})
+    text = (
+        "intro\n```\nestimate_constants is described below\n```\n"
+        f"```json\n{constants}\n```\n"
+    )
+    definitions = tmp_path / "estimate.md"
+    definitions.write_text(text)
+    assert lookup.load_constants(str(definitions))[1] == {
+        "registry_path": "registry.json"
+    }
+    assert lookup.definitions_hash(text) is not None
+    assert lookup.read_registry_path(str(definitions)) == ("registry.json", None)
+    found = ef.registry_from_constants(definitions, tmp_path)
+    assert found == str(tmp_path / "registry.json")
+
+    definitions.write_text(text + f"```json\n{constants}\n```\n")
+    assert lookup.load_constants(str(definitions))[1] == {}
+    assert lookup.read_registry_path(str(definitions))[0] is None
+    assert ef.registry_from_constants(definitions, tmp_path) is None

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index b63319ff0a..a63c492135 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -148,10 +148,9 @@ only file written, and ``result.json`` when ``--out`` is given.
     from ``registry_sha256``, or the file cannot be read) or ``definitions
     changed since table <date>`` (the hash of ``--constants`` with its constants
     block removed differs from ``definitions_sha256``, or cannot be computed).
-    The definitions rule follows ``definitions_hash`` of the package table
-    builder: remove the constants block (``constants_spans``) from its opening
-    fence line to its closing fence line, both included, and hash the rest as
-    UTF-8. Editing an owner value inside the
+    The definitions rule is ``definitions_hash`` of this script: remove the
+    constants block (``constants_spans``) from its opening fence line to its
+    closing fence line, both included, and hash the rest as UTF-8. Editing an owner value inside the
     block therefore never changes the hash. Nothing in the table is trusted
     beyond these checks: a figure that is not well formed is ``invalid`` too.
 
@@ -825,13 +824,11 @@ def _constants_span(lines: list[str]) -> tuple[int, int] | None:
 def definitions_hash(text: str) -> str | None:
     """SHA-256 (hex) of ``text`` without its ``estimate_constants`` block.
 
-    The package table builder keeps its own rule (it takes the block that
-    mentions the word): when exactly one fenced block mentions it, both remove
-    the same lines, and with a second such block the builder stops with an
-    error. The lines from the
-    opening fence line to the closing fence line of the one block that holds
-    ``estimate_constants`` are removed, the rest is hashed as UTF-8. ``None``
-    when the text has no such block or more than one.
+    The lines from the opening fence line to the closing fence line of the one
+    constants block (``constants_spans``) are removed, the rest is hashed as
+    UTF-8. ``None`` when the text has no such block or more than one. The
+    package table builder keeps its own rule: it takes the one fenced block
+    that mentions ``estimate_constants``, whether or not that block parses.
     """
     lines = text.splitlines(keepends=True)
     span = _constants_span(lines)

Earlier blocking findings of this start (empty on the first review): 
F2.2 the definitions_hash docstring still said both rules remove the same lines when exactly one block mentions the word; that is false when the block does not parse.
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
