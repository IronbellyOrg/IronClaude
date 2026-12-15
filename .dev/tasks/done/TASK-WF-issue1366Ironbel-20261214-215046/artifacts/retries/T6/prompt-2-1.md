1e7a202a5ac61d6f6f20ef34410f228116451320
Review one task for spec compliance.

Task brief: ## Task 6: Pin the protocol text with a static test

Depends on: Task 3, Task 4, Task 5

Create `tests/pr_submit/test_worktree_protocol.py`, in the style of `tests/pr_submit/test_static_grep.py`. It asserts: the command file has `[--worktree <path>]` in the hint and a `| `--worktree` row, the Activation list and `**Will Not:**` line name it; SKILL.md has the Required Input row, the `## Worktree binding` section with the tokens `worktree_same_repo`, `worktree_invalid`, `git -C "$WT"`, `make -C "$WT"`, `uv --directory "$WT"`, `uv --directory "$WT" lock`, `--root "$WT"`, `--worktree "$WT"`, `pr_head_ok`, `pr_head_mismatch`, the `OPERATOR_PENDING` sentence and the Error Handling row; `$WT` appears in the Wave 0 head-binding bullet next to `git -C "$WT" branch --show-current`; the preamble opens both conflict refs, the one in `conflict-mechanical.md` naming `probe-merge.sh` and `finish-merge.sh` only; every `scripts/probe-merge.sh` and `finish-merge.sh` start in the protocol text, and the evidence-script start in `refs/conflict-intent.md`, sits under a preamble or the binding section that names `--worktree "$WT"`; the three scripts' `Usage` headers name `--worktree`; every fenced line in the two refs that starts with `git ` comes after the preamble (so no git line precedes the binding).

Acceptance criteria:
- `uv run pytest tests/pr_submit -q` passes, including the new file, and the new file fails if the section, a preamble or a script's Usage line is removed.
- The test file adds fewer than 150 lines.

AC ids: T6.AC1 = `uv run pytest tests/pr_submit -q` passes, including the new file, and the new file fails if the section, a preamble or a script's Usage line is removed.; T6.AC2 = The test file adds fewer than 150 lines.
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: 1e7a202a5ac61d6f6f20ef34410f228116451320
Diff against the start snapshot: diff --git a/tests/pr_submit/test_worktree_protocol.py b/tests/pr_submit/test_worktree_protocol.py
new file mode 100644
index 000000000..0aba06218
--- /dev/null
+++ b/tests/pr_submit/test_worktree_protocol.py
@@ -0,0 +1,147 @@
+"""Static pins for the ``--worktree`` option text (issue 1366).
+
+The behaviour is tested in ``test_worktree_binding.py`` and ``test_worktree_scripts.py``;
+this file pins the protocol text that tells the model to use them: the command file, the
+``## Worktree binding`` section of SKILL.md, the preamble that opens each conflict ref and
+the ``Usage`` header of each script. Removing any of those makes a test here fail.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "pr-submit.md"
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
+SKILL = SKILL_DIR / "SKILL.md"
+MECHANICAL = SKILL_DIR / "refs" / "conflict-mechanical.md"
+INTENT = SKILL_DIR / "refs" / "conflict-intent.md"
+SCRIPTS = ("probe-merge.sh", "finish-merge.sh", "collect-conflict-evidence.sh")
+
+BINDING_TOKENS = (
+    "worktree_same_repo",
+    "worktree_invalid",
+    'git -C "$WT"',
+    'make -C "$WT"',
+    'uv --directory "$WT"',
+    'uv --directory "$WT" lock',
+    '--root "$WT"',
+    '--worktree "$WT"',
+    "scripts/probe-merge.sh",  # SKILL.md's own script starts rest on this sentence
+    "scripts/finish-merge.sh",
+    "evidence script",
+    "pr_head_ok",
+    "pr_head_mismatch",
+    "OPERATOR_PENDING",
+)
+
+
+def _text(path: Path) -> str:
+    return path.read_text(encoding="utf-8")
+
+
+def _binding_section() -> str:
+    match = re.search(r"^## Worktree binding.*?(?=^## )", _text(SKILL), re.S | re.M)
+    assert match, "SKILL.md lost its '## Worktree binding' section"
+    return match.group(0)
+
+
+def _preamble(ref: Path) -> tuple[int, str]:
+    """The blockquote that opens the ref: its line number and text."""
+    lines = _text(ref).splitlines()
+    for number, line in enumerate(lines[:6]):
+        if line.startswith("> With `--worktree <path>`"):
+            return number, line
+    raise AssertionError(f"{ref.name} lost its --worktree preamble")
+
+
+def test_command_file_documents_the_option() -> None:
+    text = _text(COMMAND)
+    hint = next(line for line in text.splitlines() if line.startswith("argument-hint:"))
+    assert "[--worktree <path>]" in hint
+    assert "| `--worktree <path>` |" in text
+    assert re.search(r"^- `--worktree <path>`", text, re.M), (
+        "Activation list item missing"
+    )
+    will_not = next(
+        line for line in text.splitlines() if line.startswith("**Will Not:**")
+    )
+    assert "--worktree" in will_not
+
+
+def test_skill_has_required_input_row_and_binding_section() -> None:
+    assert "| `--worktree <path>` |" in _text(SKILL)
+    section = _binding_section()
+    for token in BINDING_TOKENS:
+        assert token in section, f"Worktree binding section lost {token!r}"
+    assert 'git -C "$WT" status --porcelain=v1 -z --untracked-files=all' in section
+    assert "OPERATOR_PENDING" in section and "adds no new rule" in section
+
+
+def test_skill_error_row_and_head_binding_bullet_use_the_bound_folder() -> None:
+    lines = _text(SKILL).splitlines()
+    rows = [
+        line
+        for line in lines
+        if line.startswith("| `--worktree <path>` is not a worktree")
+    ]
+    assert rows and "worktree_invalid" in rows[0], "Error Handling row missing"
+    bullet = next(line for line in lines if line.startswith("- **Wave 0 head binding"))
+    assert 'git -C "$WT" branch --show-current' in bullet and "pr_head_ok" in bullet
+
+
+def test_conflict_refs_open_with_a_preamble_before_any_git_line() -> None:
+    for ref in (MECHANICAL, INTENT):
+        number, preamble = _preamble(ref)
+        for token in (
+            'git -C "$WT"',
+            'make -C "$WT"',
+            'uv --directory "$WT"',
+            "lock_trust_findings",
+        ):
+            assert token in preamble, f"{ref.name} preamble lost {token!r}"
+        assert "linked worktree" in preamble
+        first_git = next(
+            i
+            for i, line in enumerate(_text(ref).splitlines())
+            if line.startswith("git ")
+        )
+        assert number < first_git, (
+            f"{ref.name}: a git line precedes the binding preamble"
+        )
+
+
+def test_each_script_start_sits_under_a_preamble_that_names_the_option() -> None:
+    mechanical = _preamble(MECHANICAL)[1]
+    assert (
+        "scripts/probe-merge.sh" in mechanical
+        and "scripts/finish-merge.sh" in mechanical
+    )
+    assert (
+        "collect-conflict-evidence" not in mechanical
+        and "the evidence script" in mechanical
+    )
+    assert '--worktree "$WT"' in mechanical
+    assert "scripts/collect-conflict-evidence.sh" in _preamble(INTENT)[1]
+    # every start of one of the three scripts in a ref is named by that ref's preamble
+    git_scripts = (
+        r"^scripts/((?:probe-merge|finish-merge|collect-conflict-evidence)\.sh)"
+    )
+    for ref in (MECHANICAL, INTENT):
+        starts = re.findall(git_scripts, "\n".join(_text(ref).splitlines()[4:]), re.M)
+        assert starts, f"{ref.name} has no script start"
+        for name in starts:
+            assert f"scripts/{name}" in _preamble(ref)[1], f"{ref.name}: {name}"
+
+
+def test_script_usage_headers_name_the_option() -> None:
+    for name in SCRIPTS:
+        header = re.search(
+            r"^# Usage.*?(?=^# Output)",
+            _text(SKILL_DIR / "scripts" / name),
+            re.S | re.M,
+        )
+        assert header and "--worktree" in header.group(0), (
+            f"{name} Usage header lost --worktree"
+        )

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/pr_submit/test_worktree_protocol.py b/tests/pr_submit/test_worktree_protocol.py
index abcce667a..0aba06218 100644
--- a/tests/pr_submit/test_worktree_protocol.py
+++ b/tests/pr_submit/test_worktree_protocol.py
@@ -28,6 +28,9 @@ BINDING_TOKENS = (
     'uv --directory "$WT" lock',
     '--root "$WT"',
     '--worktree "$WT"',
+    "scripts/probe-merge.sh",  # SKILL.md's own script starts rest on this sentence
+    "scripts/finish-merge.sh",
+    "evidence script",
     "pr_head_ok",
     "pr_head_mismatch",
     "OPERATOR_PENDING",
@@ -121,12 +124,15 @@ def test_each_script_start_sits_under_a_preamble_that_names_the_option() -> None
     )
     assert '--worktree "$WT"' in mechanical
     assert "scripts/collect-conflict-evidence.sh" in _preamble(INTENT)[1]
-    mechanical_text = _text(MECHANICAL)
-    assert (
-        "scripts/probe-merge.sh" in mechanical_text
-        and "scripts/finish-merge.sh" in mechanical_text
+    # every start of one of the three scripts in a ref is named by that ref's preamble
+    git_scripts = (
+        r"^scripts/((?:probe-merge|finish-merge|collect-conflict-evidence)\.sh)"
     )
-    assert "scripts/collect-conflict-evidence.sh" in _text(INTENT)
+    for ref in (MECHANICAL, INTENT):
+        starts = re.findall(git_scripts, "\n".join(_text(ref).splitlines()[4:]), re.M)
+        assert starts, f"{ref.name} has no script start"
+        for name in starts:
+            assert f"scripts/{name}" in _preamble(ref)[1], f"{ref.name}: {name}"
 
 
 def test_script_usage_headers_name_the_option() -> None:
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_worktree_protocol.py:112 anchor="every `scripts/probe-merge.sh` and `finish-merge.sh` start in the protocol text, and the evidence-script start in `refs/conflict-intent.md`, sits under a preamble or the binding section that names `--worktree \"$WT\"`" chk=n,n,n,y family=test-coverage-gap fix=in the binding-section test also assert that the section names scripts/probe-merge.sh and scripts/finish-merge.sh next to --worktree "$WT"; replace the whole-file presence checks with a per-start check first=start origin=new: the test pinned the script-start clause only for the mechanical ref preamble; SKILL.md own starts (lines 321 and 325) rest on SKILL.md:262, which was not pinned, and the whole-file presence asserts proved nothing.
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
