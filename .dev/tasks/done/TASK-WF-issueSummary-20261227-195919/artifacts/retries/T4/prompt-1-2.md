187d7fc19d7dcff537c9ae09b628c51cc4c0152c
Review one task for spec compliance.

Task brief: task T4; AC ids T4.AC1.. number the Acceptance criteria bullets in order
## Task 4: Write the statement outcomes for the pull request and run the checks

Depends on: Task 2
Depends on: Task 3

Write `./artifacts/pr-description.md`, the text the pull request description is built from. It holds one line for each of the 27 statements of the issue's Findings list: eight settled by pull request 2035 (C-0704, C-0707, C-0708, C-0004, C-1163, C-0737 fixed at 89f860c99b; C-0992 and C-1002 not a defect, quoting their own statement); seven by pull request 2042 (C-0741 to C-0746 without C-0740 fixed at ae5ee2a2fb, and C-0740 not a defect since pull request 1993, naming `src/superclaude/execution/__init__.py:14` read at 38aa6cdf41); C-1221, C-1222 and C-0870 as `open: removal waits for the owner's decision that the old execution engine is retired`; C-0756, C-0757, C-0758, C-0871 and C-0873 as fixed with `commit: pending` until the commit exists, and the C-0871 and C-0873 lines say the fix covers `pm_agent` only (F5); C-0738, C-0739, C-0846 and C-0847 as `known note: planned in part 4`. It states that this part removes, moves or merges no file, names the removed names of Task 3, has a known note that the execution modules still create folders on construction and use local time, holds the line `Refs IronbellyOrg/IronClaude#1776`, and one line for each changed file outside the source's allowed list with the reason. The pull request itself is opened later with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, not by this task.

Covers: REQ-1776001, REQ-1776004, REQ-1776005, REQ-1776006

Acceptance criteria:
- The artifact holds exactly 27 statement lines, one per C-number.
- It names issue 1776 on exactly one line, with `Refs`, and names `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
- `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- `uv run pytest tests/unit tests/integration -q`, `make lint` and `make sync-dev && make verify-sync` pass; `git status --short` lists, outside `.dev/`, only the files named by these tasks (M2).
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 3 only. Parts 1 and 2 merged as pull requests 2035 and 2042.
- Part 3: statements C-0756, C-0757, C-0758, C-0871, C-0873 and the string arguments in `tests/unit/test_reflexion.py`. Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- Do not delete `src/superclaude/execution/reflection.py` or `self_correction.py` and do not change anything under `src/superclaude/execution/`; their removal waits for the owner.
- The pull request names issue 1776 with `Refs`, not `Fixes`.
- No plugin fixture and no public method is removed or renamed.
- Do not edit inside any four-backtick fence of `docs/developer-guide/technical-architecture.md`.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

Explicit task instructions from the coordinator, applying on top of the plan:
# Coordinator changes received after the plan was approved (2026-12-27)

The approved plan text is unchanged. These words from the coordinator apply on top of it.

> [coordinator] Veto on one item while you build part 3 (record it in the plan folder and PR body): keep HALLUCINATION_RED_FLAGS, it is public through the superclaude import and outside code could read it; record that part of C-0756 as kept with that reason, not as fixed. Do the other part of the same finding, which the plan omits: say in the docstrings that the checks read caller-supplied flags. Also fix the layout note at pytest_plugin.py:87-88, since the reflexion_pattern fixture will no longer pre-create the mistakes folder.

What this changes:

- Task 2 also corrects the layout note in `src/superclaude/pytest_plugin.py`.
- Task 3 keeps `SelfCheckProtocol.HALLUCINATION_RED_FLAGS`. It removes the two unused helpers only, and adds to the `ConfidenceChecker` and `SelfCheckProtocol` docstrings that the checks read what the caller supplies. The reference search after the change still finds the kept list.
- Task 4 records the list as "kept: public through the superclaude import and outside code could read it", not as fixed.

Start sha: 187d7fc19d7dcff537c9ae09b628c51cc4c0152c
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md
new file mode 100644
index 0000000000..27e45f76a3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md
@@ -0,0 +1,80 @@
+## Summary
+
+Part 3 of 4 of the audit clean-up of the small Python packages: the rest of `superclaude.pm_agent`.
+
+- **Error memory lookup:** only a record with a solution is reported as a known solution; an error that was only recorded no longer is.
+- **Mistake documents:** the file name made from `test_name` can no longer leave the mistakes folder. A changed name gets `~` and a short hash.
+- **Behaviour change:** `ReflexionPattern()` creates no folders until it records, and timestamps and file dates are now UTC.
+- **Unused code:** `ConfidenceChecker._has_existing_patterns` and `_has_clear_path` are removed. The class descriptions now say the checks read what the caller supplies.
+
+This part removes, moves or merges no file.
+
+Refs IronbellyOrg/IronClaude#1776
+
+Open this with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.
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
+Part 3 (this pull request):
+
+- C-0756: two unused helpers removed and the docstrings corrected (commit: pending). `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` is kept, not fixed: it is public through the `superclaude` import and outside code could read it
+- C-0757: fixed (commit: pending)
+- C-0758: fixed (commit: pending)
+- C-0871: fixed for `pm_agent` only (commit: pending)
+- C-0873: fixed for `pm_agent` only (commit: pending)
+
+Part 4 (`contracts/` and `tools/arch_lint.py`):
+
+- C-0738: known note: planned in part 4
+- C-0739: known note: planned in part 4
+- C-0846: known note: planned in part 4
+- C-0847: known note: planned in part 4
+
+## Known notes
+
+- `execution/reflection.py` and `execution/self_correction.py` still create folders on construction and use local time.
+- Synthetic example rows in the memory documents still show timestamps without a zone.
+- On a disk that ignores letter case, two test names differing only in case still share one mistake document, as before.
+- No test checks that a `test_name` that is not text still records, beyond the number used in the file name test.
+- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The "open" and "known note" lines and the kept list are a departure: no follow-up issues are filed.
+
+## Files outside the issue's per-file list
+
+- `docs/user-guide/memory-system.md`: described the old lookup, folder creation, local time and raw file names.
+- `docs/memory/README.md`: said the first matching row is returned.
+- `docs/memory/pm_context.md`: said the first stored row is returned.
+- `docs/memory/token_efficiency_validation.md`: said the first stored row is returned.
+- `docs/mcp/mcp-integration-policy.md`: said the first stored row is returned.
+- `docs/reference/pm-agent-autonomous-reflection.md`: said the first match is returned, possibly without a solution.
+
+## Checks
+
+- `uv run pytest tests/unit tests/integration -q`: 1628 passed, 1 skipped.
+- `make lint` and `make sync-dev && make verify-sync` pass; `import superclaude` prints 6.5.0, the version in `pyproject.toml`.
+- The new tests for unsolved records, the folders, the file names and the UTC time failed before the change and pass after it. The test for a stored line that is not an object is a regression guard: it also passes on the old code.
+
+🤖 Generated with [Claude Code](https://claude.com/claude-code)
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t4-checks.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t4-checks.md
new file mode 100644
index 0000000000..b4e7844577
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/t4-checks.md
@@ -0,0 +1,25 @@
+argv: cat /tmp/claude-1000/-home-coder-workspaces-worktrees-IronClaude-issue-1776/ba7d7931-6b37-4ed4-b9b3-27f406a21da5/tasks/b41ri2com.output
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=18 of=18 truncated=no
+raw: .dev/evidence/T4/t4-checks-20261227T202834Z-0662c990.log sha256=0662c990f5bfa1642733da1253a214d0d7b9a7aafabbdc6b1dcffd66f2cf80a6 bytes=855 lines=18 redactions=0
+@@ raw 1-18 sha256=0662c990f5bfa1642733da1253a214d0d7b9a7aafabbdc6b1dcffd66f2cf80a6
+6.5.0
+7:version = "6.5.0"
+  /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1776
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+1628 passed, 1 skipped, 1 warning in 683.27s (0:11:23)
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+
+[exited with code 0]

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md
index e3a0c0b7bb..27e45f76a3 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-195919/artifacts/pr-description.md
@@ -56,7 +56,7 @@ Part 4 (`contracts/` and `tools/arch_lint.py`):
 
 ## Known notes
 
-- The modules under `execution/` still create folders on construction and use local time.
+- `execution/reflection.py` and `execution/self_correction.py` still create folders on construction and use local time.
 - Synthetic example rows in the memory documents still show timestamps without a zone.
 - On a disk that ignores letter case, two test names differing only in case still share one mistake document, as before.
 - No test checks that a `test_name` that is not text still records, beyond the number used in the file name test.
@@ -75,6 +75,6 @@ Part 4 (`contracts/` and `tools/arch_lint.py`):
 
 - `uv run pytest tests/unit tests/integration -q`: 1628 passed, 1 skipped.
 - `make lint` and `make sync-dev && make verify-sync` pass; `import superclaude` prints 6.5.0, the version in `pyproject.toml`.
-- The new tests for the lookup, the folders, the file names and the UTC time failed before the change and pass after it.
+- The new tests for unsolved records, the folders, the file names and the UTC time failed before the change and pass after it. The test for a stored line that is not an object is a regression guard: it also passes on the old code.
 
 🤖 Generated with [Claude Code](https://claude.com/claude-code)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=artifacts/pr-description.md:78 the description said every new lookup test failed before the change; the non-object line test passes on the old code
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
