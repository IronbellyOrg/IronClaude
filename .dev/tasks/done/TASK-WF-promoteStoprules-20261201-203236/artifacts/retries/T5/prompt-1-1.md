f4c57ff11a716267746361de5f4efaa06b64486f
Review one task for spec compliance.

Task brief: ## Task 5: Add the design-document pointer and the routing-test addition (rows 1 and 9)

Depends on: Task 2

Row 1: in `docs/designs/spec-panel-review-loop.md`, add one bullet after the existing bullet at line 158 (archive line 159) that points to `docs/designs/spec-panel-stoprule.md`; take the wording of the bullet from the archive copy `docs/designs/spec-panel-review-loop.md` (sha256 `e1d16bc955d68d2205f37b8cea0893b5b2f1ed54320d1e61b6e7d7a603b4523b`), do not copy the whole file, and change no other line. Row 9: in `tests/recommend/test_routing_refresh.py` add `"spec-panel-stoprule"` to the set `_POST_REFRESH_ADDITIONS` (line 37, currently `{"closeout", "graph", "impact", "issue", "sweep", "worktrees"}`), keeping the set sorted, and change no other line (the archive copy has 690 lines against 704 here, so it is never copied).

Acceptance criteria:
- `git diff --stat` for these two files shows one added line in `docs/designs/spec-panel-review-loop.md` and one changed line in `tests/recommend/test_routing_refresh.py`.
- `uv run pytest tests/recommend/test_routing_refresh.py -q` passes (the shipped-command comparison at lines 661 to 662 now sees `spec-panel-stoprule` on both sides).
- The new pointer bullet's link target `docs/designs/spec-panel-stoprule.md` exists.


AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 5 in order: T5.AC1 is the first bullet, T5.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: f4c57ff11a716267746361de5f4efaa06b64486f
Diff against the start snapshot: Task T5 edited two existing tracked files. Diff against HEAD (git diff -U0), which is also the diff against the start snapshot because both files were clean before this task:

diff --git a/docs/designs/spec-panel-review-loop.md b/docs/designs/spec-panel-review-loop.md
index 40350a06b..c3d97daf8 100644
--- a/docs/designs/spec-panel-review-loop.md
+++ b/docs/designs/spec-panel-review-loop.md
@@ -158,0 +159 @@ Limit stated plainly: every rule here is prose read by a model. The tests prove
+- **Computed-verdict variant (experimental)**: `docs/designs/spec-panel-stoprule.md` describes `/sc:spec-panel-stoprule`, where a script computes the review-loop verdict, cap and Reviser brief from a sealed claim ledger (issue #346).
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index 5c499bb25..74985fa0e 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -37 +37 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
-_POST_REFRESH_ADDITIONS = {"closeout", "graph", "impact", "issue", "sweep", "worktrees"}
+_POST_REFRESH_ADDITIONS = {"closeout", "graph", "impact", "issue", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip

The bullet's wording is the archive's own: /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/docs/designs/spec-panel-review-loop.md line 159 (the archive copy adds exactly this one bullet after the line the task names). The set in tests/recommend/test_routing_refresh.py is kept on one line with a trailing "# fmt: skip" because ruff format would otherwise split a 7-name set over eight lines, and the task says to change one line.
Task-owned evidence (taken after the edits; cite as ./artifacts/t5-checks.log:<line>): /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/t5-checks.log. It holds git diff --stat, the diffs, the link target listing, ruff results, the routing test run with the edit (143 passed) and the same run with the edit reverted (the shipped-command comparison fails; restored by hash).

Codegraph context
index_state: fresh
checked_at: 2026-12-01T20:40:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the only changed symbol is the module constant _POST_REFRESH_ADDITIONS in tests/recommend/test_routing_refresh.py. Its readers (Grep word-boundary, read by the orchestrator): that file's own comparison at the shipped-command test; no other file refers to it.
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
