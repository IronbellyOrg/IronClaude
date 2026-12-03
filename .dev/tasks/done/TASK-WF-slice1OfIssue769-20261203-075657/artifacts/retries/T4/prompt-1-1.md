cf309da8bccba4f99a7a7ab35a3bfd84f8b2eaef
Review one task for spec compliance.

Task brief: 
## Task 4: Add the CLAUDE.md size ratchet and run the regression gate

Depends on: Task 3

In `tests/core/test_project_claude_md_absolute_rules.py` add a size ratchet: the byte length of the repo-root `CLAUDE.md` must be at most the current length (29,163 bytes; confirm with `wc -c CLAUDE.md` before writing the literal). The failure message says the ceiling only ever moves down, lowering it is part of a trim PR, and raising it needs the owner's yes. Add a comment naming the later stage 1 target (about 20,000 characters) and stage 2 target (about 17,400) from issue 769, without enforcing them. Then run the regression gate and fix only failures caused by the two new files: `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/unit/test_cli_install.py -q`, `uv run ruff check tests/agents/test_agent_frontmatter_policy.py tests/core/test_project_claude_md_absolute_rules.py`, `uv run ruff format --check` on the same two files, and `make verify-sync`.

Acceptance criteria:
- T4.AC1: The ratchet test passes now, and an in-memory negative test shows a longer text fails it.
- T4.AC2: The regression gate command passes; the only tolerated failures are the two known tests in `tests/cli/eval/test_claude_process_adapter.py` when `ruff` is missing from the venv (that file is not in the gate list, so none are expected).
- T4.AC3: `ruff check` and `ruff format --check` report no problem for the two new files, and `make verify-sync` passes.
- T4.AC4: `git status` shows exactly the two new test files under `tests/` plus this package, and no path under `.claude/`.
Global constraints: 
- Tests only: create `tests/agents/test_agent_frontmatter_policy.py` and `tests/core/test_project_claude_md_absolute_rules.py`. Edit no file under `src/superclaude/agents/`, `plugins/superclaude/agents/` or `CLAUDE.md`, and no existing test.
- Pin the state of the branch as it is now (it equals origin/integration at 806810a3a). Do not fix, trim or "improve" anything the tests find.
- No live model run. Run Python only through `uv run`. Do not stage anything under `.claude/`.
- Style follows the neighbouring tests: plain pytest functions, `Path(__file__).resolve().parents[2]` for the repo root, a regex frontmatter reader like the one in `tests/agents/test_workflow_reviser_readonly.py`.
- Every pin carries a failure message that says what changed and that the change needs the owner's yes in the issue 769 thread before the pin is refreshed.
Start sha: cf309da8bccba4f99a7a7ab35a3bfd84f8b2eaef
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T08:13:02Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran: the task adds module-level constants and tests to a new file and changes no existing symbol).

diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
index 9a724ec44..880e54c4c 100644
--- a/tests/core/test_project_claude_md_absolute_rules.py
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -77,3 +77,26 @@ def test_pin_detects_a_one_word_edit() -> None:
     text = f"# t\n\n{_WORKTREE}\nevery worktree gets an agent\n\n## next\n"
     edited = text.replace("every", "some")
     assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))
+
+
+# Size ratchet: the ceiling only ever moves down. A trim PR lowers it to the new size;
+# raising it needs the issue 769 owner's yes. Later targets from issue 769 (not enforced
+# here): about 20,000 characters after stage 1 and about 17,400 after stage 2.
+_MAX_CLAUDE_MD_BYTES = 29163
+
+
+def _over_ceiling(size: int) -> bool:
+    return size > _MAX_CLAUDE_MD_BYTES
+
+
+def test_claude_md_does_not_grow() -> None:
+    size = len(CLAUDE_MD.read_bytes())
+    assert not _over_ceiling(size), (
+        f"CLAUDE.md is {size} bytes, over the ceiling of {_MAX_CLAUDE_MD_BYTES}; "
+        f"the ceiling only moves down, and raising it needs the issue 769 owner's yes"
+    )
+
+
+def test_size_ratchet_detects_growth() -> None:
+    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
+    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)

Task-owned evidence files (full contents on disk; outcome lines quoted):
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-lint.log
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-rest.log
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-audit.log
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-verify-sync.log
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-lint.log:3:All checks passed!
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-lint.log:5:2 files already formatted
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-rest.log:342:==== 10606 passed, 12 skipped, 2 xfailed, 5 warnings in 1010.18s (0:16:50) =====
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-rest.log:343:rc=0
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-audit.log:108:====================== 1097 passed, 2 warnings in 17.06s =======================
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-audit.log:109:rc=0
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-verify-sync.log:212:✅ All components in sync.
.dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-verify-sync.log:213:rc=0
git status --short outside .dev/tasks:
?? tests/agents/test_agent_frontmatter_policy.py
?? tests/core/test_project_claude_md_absolute_rules.py
git diff --stat of tracked files: (empty)
First full gate run, kept for the record (before `make sync-dev` created the gitignored .claude/ dev copies this fresh worktree lacked): .dev/tasks/to-do/TASK-WF-slice1OfIssue769-20261203-075657/artifacts/t4-pytest-first-run-before-sync-dev.log:737 = 12 failed, 11679 passed, 11 errors, all in tests/audit mirror-parity tests and `make verify-sync` drift; both clear after `make sync-dev`. The gate was then re-run in the two clean logs above (tests/audit alone, and every other listed directory).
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
