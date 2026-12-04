d63df1f1cc9d2cdbd8207d301546bcde7037eddf
Review one task for spec compliance.

Task brief: T2 = "Task 2: Extract Orca commands from the whole skill folder and check them against the table" (depends on Task 1, already complete). Body: In `tests/skills/test_coordinator_protocol.py` add, next to the existing checkers: a regex that finds a lowercase `orca` or `orca-ide` not preceded by a word character, `/`, `.` or `-` and followed by whitespace, so `refs/orca-guide.md` and "Orca's" never match and the loader's wrapper form `timeout "$limit" orca skills get orchestration 2>/dev/null` does match; a helper `_orca_commands(skill_dir)` that reads `SKILL.md` plus every file of `_files(skill_dir)` (refs, templates and `scripts/load-guide.sh`) the way `check_codes` does and returns `(file name, words, line)` for each command, where the words stop at the first token that starts with `-`, `<`, `$`, a quote, a backtick or a redirect; a helper `_allowed_commands(skill_dir)` that parses the table of `## Allowed Orca commands` with `_section` into rows keyed by their words (binary dropped) with the `Run by` and `Condition` cells; and `check_orca_commands(skill_dir)` that fails with the file and command named when the section is missing, has no row or more than 12 rows, or when a found command does not start with the words of any row. Add a one-line comment `shortcut: text lint; an invoked binary held in a variable is not seen, revisit if a script ever builds the command name at run time`.
AC ids and text:
T2.AC1: `check_orca_commands(SKILL_DIR)` passes on the real skill, and a new positive test `test_every_orca_command_of_the_skill_is_in_the_allowed_table` asserts that the extraction found `("skills", "get", "orchestration")` in `scripts/load-guide.sh` and `("orchestration", "worker-start")` in `refs/start-worker.md`, so a Markdown-only scan cannot pass.
T2.AC2: The existing tests of the file and `check_codes` behave as before (same E- token equality), and the new code adds no module outside `tests/skills/test_coordinator_protocol.py`.
T2.AC3: `uv run ruff check tests/skills/test_coordinator_protocol.py` and `uv run ruff format --check tests/skills/test_coordinator_protocol.py` pass.
Global constraints: ## Constraints of the plan: (1) Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built. (2) The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards. (3) Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module. (4) `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row. (5) Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`. (6) Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.
Start sha: d63df1f1cc9d2cdbd8207d301546bcde7037eddf
Diff against the start snapshot:
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
@@ -42,6 +42,11 @@ REF_FORBIDDEN = (
 E_TOKEN_RE = re.compile(r"\bE-[A-Z]+(?:-[A-Z]+)*\b")
+# A lowercase orca (or orca-ide) that starts a command: not inside a longer word or a
+# path (refs/orca-guide.md) and followed by whitespace, so prose "Orca's" never matches.
+ORCA_START_RE = re.compile(r"(?<![\w/.\-])orca(?:-ide)?[ \t]+")
+ALLOWED_HEADING = "## Allowed Orca commands"
+MAX_ALLOWED_ROWS = 12
@@ -205,6 +210,68 @@ def check_codes(skill_dir: Path) -> None:
     )
 
 
+# shortcut: text lint; an invoked binary held in a variable is not seen, revisit if a
+# script ever builds the command name at run time
+def _command_words(rest: str) -> tuple[str, ...]:
+    """The words of one command: up to the first flag, redirect, quote or closing mark."""
+    words: list[str] = []
+    for token in rest.split():
+        if token[0] in "-<$\"'`(|&;>)" or re.match(r"\d*[<>]", token):
+            break
+        word = token.rstrip("`,.;:)|")
+        if word:
+            words.append(word)
+        if word != token:  # a closing backtick or punctuation ends the command
+            break
+    return tuple(words)
+
+
+def _orca_commands(skill_dir: Path) -> list[tuple[str, tuple[str, ...], str]]:
+    """Every orca command in SKILL.md and the folder's files: (relative path, words, line)."""
+    found = []
+    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
+        rel = path.relative_to(skill_dir).as_posix()
+        for line in path.read_text(encoding="utf-8").splitlines():
+            starts = list(ORCA_START_RE.finditer(line))
+            for i, start in enumerate(starts):
+                end = starts[i + 1].start() if i + 1 < len(starts) else len(line)
+                found.append((rel, _command_words(line[start.end() : end]), line))
+    return found
+
+
+def _allowed_commands(skill_dir: Path) -> dict[tuple[str, ...], dict[str, str]]:
+    """Rows of the allowed-commands table, keyed by their words (binary dropped)."""
+    text = _skill_md(skill_dir)
+    assert ALLOWED_HEADING in text, f"SKILL.md has no '{ALLOWED_HEADING}' section"
+    rows: dict[tuple[str, ...], dict[str, str]] = {}
+    count = 0
+    for line in _section(text, ALLOWED_HEADING, "\n## ").splitlines():
+        cells = [c.strip() for c in line.strip().strip("|").split("|")]
+        if not line.startswith("|") or not cells[0].startswith("`"):
+            continue  # the header, the separator or prose
+        assert len(cells) == 4, f"allowed-table row without four cells: {line!r}"
+        count += 1
+        binary, *words = _unquote(cells[0]).split()
+        assert binary in ("orca", "orca-ide") and words, f"bad command: {cells[0]}"
+        assert tuple(words) not in rows, f"duplicate allowed-table row: {cells[0]}"
+        rows[tuple(words)] = {
+            "run_by": cells[1],
+            "where": cells[2],
+            "condition": cells[3],
+        }
+    assert 1 <= count <= MAX_ALLOWED_ROWS, f"the allowed table has {count} rows"
+    return rows
+
+
+def check_orca_commands(skill_dir: Path) -> None:
+    allowed = _allowed_commands(skill_dir)
+    for rel, words, _line in _orca_commands(skill_dir):
+        assert any(words[: len(key)] == key for key in allowed), (
+            f"{rel}: orca command not in the allowed table: "
+            f"{' '.join(words) or '(no words)'}"
+        )
+
@@ -277,6 +344,15 @@ def test_skill_md_frontmatter_headings_and_size() -> None:
+def test_every_orca_command_of_the_skill_is_in_the_allowed_table() -> None:
+    check_orca_commands(SKILL_DIR)
+    found = {(rel, words) for rel, words, _line in _orca_commands(SKILL_DIR)}
+    # The loader is a script and its command sits inside a timeout wrapper: a scan of
+    # the Markdown files only, or of one command family only, would miss it.
+    assert ("scripts/load-guide.sh", ("skills", "get", "orchestration")) in found
+    assert ("refs/start-worker.md", ("orchestration", "worker-start")) in found
+
(no other file changed; the live files are in the working tree, read them for line numbers)
Codegraph context: index_state: fresh; checked_at: 2026-12-03T23:48:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-787; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-787. Call codegraph only when index_state is fresh, never to widen scope. Dependents not in the diff (Grep/Read floor, Q2b): `_files`, `_section`, `_skill_md`, `_unquote` (reused, unchanged); no other file imports the new helpers; `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_guide_load.py` and `tests/skills/test_coordinator_return_contract.py` read the same skill folder and do not use the new helpers.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
