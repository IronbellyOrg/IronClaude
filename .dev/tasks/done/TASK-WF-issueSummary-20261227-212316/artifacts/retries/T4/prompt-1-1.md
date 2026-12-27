3dc89ec82694ba34c968c5d6c2cda3d6d017f309
Review one task for spec compliance.

Task brief: task T4; AC ids T4.AC1.. number the Acceptance criteria bullets in order
## Task 4: Write the statement outcomes for the pull request and run the checks

Depends on: Task 1
Depends on: Task 2
Depends on: Task 3

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list, copying the lines for parts 1 to 3 from `.dev/issues/1776/pr-body-p3b.md`, with the part 3 lines naming commits d688229002 and e74d03a731; C-1221, C-1222 and C-0870 stay `open: removal waits for the owner's decision that the old execution engine is retired`; C-0739, C-0846 and C-0847 are fixed with `commit: pending` until the commit exists; C-0738 is `kept: no runtime module reads the registry, and lint Check 11 guards it; the comments now say so`. It states that this part removes, moves or merges no file, holds the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776003, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number.
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration tests/contracts tests/test_progress.py tests/observe tests/sweep -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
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

Start sha: 3dc89ec82694ba34c968c5d6c2cda3d6d017f309
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/pr-description.md
new file mode 100644
index 0000000000..ac02c21cc1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/pr-description.md
@@ -0,0 +1,60 @@
+## Summary
+
+Part 4 of 4 of the audit clean-up of the small Python packages: `superclaude.contracts` and the architecture lint.
+
+- **Progress check:** a changed plan or source is reported whenever the ledger has a task record, not only after a start line. Task records with no recorded plan hash are now reported as unreadable.
+- **Architecture lint:** a file it cannot read, decode or parse is a violation (a byte order mark is still accepted). It also flags functions, unpacked assignment targets and roadmap entity patterns. `make lint-architecture` still gives it `src/superclaude/cli/` only.
+- **Constant registry:** the comments now say that no runtime module reads the constants and that the lint does.
+
+This part removes, moves or merges no file.
+
+Refs IronbellyOrg/IronClaude#1776
+
+## Findings, one line each
+
+Part 1 (pull request 2035):
+
+- C-0704: fixed (89f860c99b)
+- C-0707: fixed (89f860c99b)
+- C-0708: fixed (89f860c99b)
+- C-0004: fixed (89f860c99b)
+- C-1163: fixed (89f860c99b)
+- C-0737: fixed (89f860c99b)
+- C-0992: not a defect; the statement itself reads "No forbidden src/superclaude read or run instruction found in the refs that were checked"
+- C-1002: not a defect; the statement itself reads "No secrets were found"
+
+Part 2 (pull request 2042):
+
+- C-0741: fixed (ae5ee2a2fb)
+- C-0742: fixed (ae5ee2a2fb)
+- C-0743: fixed (ae5ee2a2fb)
+- C-0744: fixed (ae5ee2a2fb)
+- C-0745: fixed (ae5ee2a2fb)
+- C-0746: fixed (ae5ee2a2fb)
+- C-0740: not a defect since pull request 1993; `src/superclaude/execution/__init__.py:14` at 38aa6cdf41 passes `current_branch`
+- C-1221: open: removal waits for the owner's decision that the old execution engine is retired
+- C-1222: open: removal waits for the owner's decision that the old execution engine is retired
+- C-0870: open: removal waits for the owner's decision that the old execution engine is retired
+
+Part 3 (pull request 2050):
+
+- C-0756: two unused helpers removed and the docstrings corrected (d688229002). `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` is kept, not fixed: it is public through the `superclaude` import and outside code could read it
+- C-0757: fixed (d688229002)
+- C-0758: fixed (d688229002, e74d03a731)
+- C-0871: fixed for `pm_agent` only (d688229002)
+- C-0873: fixed for `pm_agent` only (d688229002)
+
+Part 4 (this pull request):
+
+- C-0738: kept: no runtime module reads the registry, and lint Check 11 guards it; the comments now say so
+- C-0739: fixed (commit: pending)
+- C-0846: fixed (commit: pending)
+- C-0847: fixed (commit: pending)
+
+## Known notes
+
+- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The "open" lines and the kept lines, including the kept constant list, are a departure: no follow-up issues are filed.
+- A lint run over all of `src/superclaude` reports four scripts of the iteration planning skill that bind their own `THRESHOLDS`; that rule is not new, and Check 11 does not scan them.
+- `docs/designs/issue-watcher.md` still says the lint has three rules.
+
+Open the pull request with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t4-checks.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t4-checks.md
new file mode 100644
index 0000000000..668e873f1b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t4-checks.md
@@ -0,0 +1,21 @@
+# Task 4 checks
+
+Recorded 2026-12-27, before the commit of part 4.
+
+## Statement record
+
+`artifacts/pr-description.md` holds 27 statement lines and names issue 1776 on one line with `Refs`.
+
+## Version
+
+`uv run python -c 'import superclaude; print(superclaude.__version__)'` printed 6.5.0; `pyproject.toml` says 6.5.0.
+
+## Tests, lint and sync
+
+- `uv run pytest tests/unit tests/integration tests/contracts tests/test_progress.py tests/observe tests/sweep -q`: 5862 passed, 1 skipped (`t4-test.md`).
+- `make lint`: exit 0 (`t4-lint.md`).
+- `make sync-dev verify-sync`: exit 0 (`t4-sync.md`).
+
+## Changed files outside `.dev/`
+
+`git status --short` listed `src/superclaude/contracts/__init__.py`, `src/superclaude/contracts/progress.py`, `src/superclaude/tools/arch_lint.py`, `tests/contracts/test_arch_lint.py` and `tests/test_progress.py`. All are named by the tasks and are on the source's allowed list.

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
