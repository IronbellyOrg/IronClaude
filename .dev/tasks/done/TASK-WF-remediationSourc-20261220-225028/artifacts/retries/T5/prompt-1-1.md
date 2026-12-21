8b7d4ed1c115beb7305afeadc2369f7448f91d28
Review one task for spec compliance.

Task brief: Task 5: Update the Codex priority wording in the severity routing reference.
Depends on: Task 1.
Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md`, the sentence at lines 23-25 that says Codex marks each finding "with a P0-P3 badge on its first line". Say instead that the badge is read from the badge line (the first line, or the line after the Codex Security Review marker and heading; see `detection-contract.md`). Leave the mapping table at lines 27-33 and every other line unchanged. This file is in `CORE_PURE_FILES` of `tests/pr_submit/test_static_grep.py` (line 37), so the new words contain no shell or version-control command token and no `gh`-style command text.
Acceptance criteria:
T5.AC1: The sentence in `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` names the badge line and both layouts, and the P0 to P3 table (`critical`, `high`, `medium`, `low`, and the Medium fallback row) is byte-identical to before.
T5.AC2: `uv run pytest tests/pr_submit/test_static_grep.py -q` passes, and `uv run pytest tests/pr_submit -q` passes in full.
Global constraints: - Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.
Start sha: 8b7d4ed1c115beb7305afeadc2369f7448f91d28
Diff against the start snapshot: Output of `git diff 8b7d4ed1c115beb7305afeadc2369f7448f91d28 -- src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` (the one product file the task touched; the Task 1 to Task 4 changes are already in the start snapshot). The live file is `/home/coder/workspaces/worktrees/IronClaude/issue-1327/src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md`, which you may Read; the two layouts are defined in the "Badge parser" paragraph of `detection-contract.md` in the same folder and implemented in `/home/coder/workspaces/worktrees/IronClaude/issue-1327/src/superclaude/pr_submit/reviewers.py` (lines 87-115).

```
@@ -22,3 +22,4 @@ carries `reviewer` (`"augment"` or `"codex"`); the rules below are reviewer-neut
 
-**Codex priority → severity hint.** Codex marks each finding with a P0-P3 badge on its first line
+**Codex priority → severity hint.** Codex marks each finding with a P0-P3 badge, read from the badge
+line: the first line, or the line after the Codex Security Review marker and `###` heading
 (`parse_codex_priority`, see `detection-contract.md`); `codex_finding_comments` turns it into an
```

Task-owned evidence files (new, untracked, in the package; Read them by path):
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t5-static-test.log (`42 passed` for tests/pr_submit/test_static_grep.py)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t5-full-test.log (`2727 passed, 1 skipped, 6 xfailed` for tests/pr_submit)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T22:53:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Dependents: this task changes only a Markdown reference; no production symbol changed, so Q2b found no dependents to list.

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
