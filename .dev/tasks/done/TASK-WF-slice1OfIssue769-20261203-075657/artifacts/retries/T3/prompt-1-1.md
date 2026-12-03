4dca4d89c07b3bb551a4991db15284e065594cab
Review one task for spec compliance.

Task brief: 
## Task 3: Create the CLAUDE.md rule-section pin test

Create `tests/core/test_project_claude_md_absolute_rules.py`. Read the repo-root `CLAUDE.md`. Cut each section from its heading line to the next line that starts a new `## ` heading (the same cut `tests/core/test_claude_md_worktree_rule.py` uses). Pin the sha256 of the text of these six sections as literals computed from the current file:

- `## ABSOLUTE RULE: Custom Command Skill Invocation`
- `## ABSOLUTE RULE: Never Stage or Commit \`.claude/\` Contents`
- `## ABSOLUTE RULE: \`.dev/tasks/\` Is Always Staged`
- `## ABSOLUTE RULE: PR Target = Fork (\`IronbellyOrg/IronClaude\`), NEVER Upstream` (this includes the Orca paragraph edited by PRs 872 and 914; pin its current text)
- `## ABSOLUTE RULE: Never Hardcode \`src/superclaude/\` Paths in Installed Primitives`
- the worktree subsection, which starts at `### Parallel Development with Git Worktrees` and ends at the next `## ` heading

Add key-phrase checks that give a readable failure when a pin breaks: the PR-target section contains `--repo IronbellyOrg/IronClaude`, `SuperClaude-Org` and `github:ironbellyorg/ironclaude`; the `.claude/` section contains `git add -f`; the `.dev/tasks/` section contains `git add .dev/tasks`; the hardcode section contains `make sync-dev` and `~/.claude/skills/<name>/SKILL.md`; the worktree section contains `--agent claude` and `every worktree gets an agent`. Check each phrase against the real text before using it and drop or adjust any that is not there verbatim.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes on the current branch.
- T3.AC2: A negative in-memory test shows that editing one word of a section changes its digest and fails the pin.
- T3.AC3: `tests/core/test_claude_md_worktree_rule.py` and `tests/core/test_claude_md_routing_block.py` still pass unchanged.
Global constraints: 
- Tests only: create `tests/agents/test_agent_frontmatter_policy.py` and `tests/core/test_project_claude_md_absolute_rules.py`. Edit no file under `src/superclaude/agents/`, `plugins/superclaude/agents/` or `CLAUDE.md`, and no existing test.
- Pin the state of the branch as it is now (it equals origin/integration at 806810a3a). Do not fix, trim or "improve" anything the tests find.
- No live model run. Run Python only through `uv run`. Do not stage anything under `.claude/`.
- Style follows the neighbouring tests: plain pytest functions, `Path(__file__).resolve().parents[2]` for the repo root, a regex frontmatter reader like the one in `tests/agents/test_workflow_reviser_readonly.py`.
- Every pin carries a failure message that says what changed and that the change needs the owner's yes in the issue 769 thread before the pin is refreshed.
Start sha: 4dca4d89c07b3bb551a4991db15284e065594cab
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T08:13:02Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran: the task adds one new test file and changes no existing symbol).

diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
new file mode 100644
index 000000000..9a724ec44
--- /dev/null
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -0,0 +1,79 @@
+"""Pin the load-bearing rule sections of the project CLAUDE.md (issue 769).
+
+Every session in this repo reads CLAUDE.md, so a trim of it (issue 769 stages 1 and 2)
+must leave the five ABSOLUTE RULE sections and the worktree section byte-identical.
+"""
+
+from __future__ import annotations
+
+import hashlib
+from pathlib import Path
+
+import pytest
+
+CLAUDE_MD = Path(__file__).resolve().parents[2] / "CLAUDE.md"
+_OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"
+
+_SKILL_RULE = "## ABSOLUTE RULE: Custom Command Skill Invocation"
+_CLAUDE_DIR_RULE = "## ABSOLUTE RULE: Never Stage or Commit `.claude/` Contents"
+_DEV_TASKS_RULE = "## ABSOLUTE RULE: `.dev/tasks/` Is Always Staged"
+_PR_RULE = (
+    "## ABSOLUTE RULE: PR Target = Fork (`IronbellyOrg/IronClaude`), NEVER Upstream"
+)
+_HARDCODE_RULE = (
+    "## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives"
+)
+_WORKTREE = "### Parallel Development with Git Worktrees"
+
+# sha256 of each section: its heading line up to the next `## ` heading.
+_SECTION_SHA256 = {
+    _SKILL_RULE: "986f9f4bb83cdfdaec4355046cfb06528c51dc846c84bb553078eec655ac3e2e",
+    _CLAUDE_DIR_RULE: "099034b26d015ee6177fc29f3940d9e0804e0123f9119e077d8e0779144d5649",
+    _DEV_TASKS_RULE: "bc9ce6b9c6a46c16827c158245a37eb5728b597c42c47fdcfa10a33b1fa0ba60",
+    _PR_RULE: "981aa71fde78a6a0a364672719bdf060f617a93af1f763b3a9d54e36d472b3a7",
+    _HARDCODE_RULE: "32f0f53afa06ac04820237a89ec473773b519749172318a1d318a5bc82f7ee66",
+    _WORKTREE: "c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207",
+}
+
+# (section, phrase) pairs that give a readable failure before the hash does.
+_KEY_PHRASES = [
+    (_PR_RULE, "--repo IronbellyOrg/IronClaude"),
+    (_PR_RULE, "SuperClaude-Org"),
+    (_PR_RULE, "github:ironbellyorg/ironclaude"),
+    (_CLAUDE_DIR_RULE, "git add -f"),
+    (_DEV_TASKS_RULE, "git add .dev/tasks"),
+    (_HARDCODE_RULE, "make sync-dev"),
+    (_HARDCODE_RULE, "~/.claude/skills/<name>/SKILL.md"),
+    (_WORKTREE, "--agent claude"),
+    (_WORKTREE, "every worktree gets an agent"),
+]
+
+
+def _section(heading: str, text: str | None = None) -> str:
+    text = CLAUDE_MD.read_text(encoding="utf-8") if text is None else text
+    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
+    return text[text.index(heading) :].split("\n## ", 1)[0]
+
+
+def _sha256(section: str) -> str:
+    return hashlib.sha256(section.encode()).hexdigest()
+
+
+@pytest.mark.parametrize("heading", list(_SECTION_SHA256))
+def test_rule_section_is_unchanged(heading: str) -> None:
+    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
+        f"CLAUDE.md section changed: {heading}; {_OWNER_YES}"
+    )
+
+
+@pytest.mark.parametrize(("heading", "phrase"), _KEY_PHRASES)
+def test_rule_section_keeps_its_key_phrase(heading: str, phrase: str) -> None:
+    assert phrase in _section(heading), (
+        f"CLAUDE.md section {heading!r} lost {phrase!r}; {_OWNER_YES}"
+    )
+
+
+def test_pin_detects_a_one_word_edit() -> None:
+    text = f"# t\n\n{_WORKTREE}\nevery worktree gets an agent\n\n## next\n"
+    edited = text.replace("every", "some")
+    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))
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
