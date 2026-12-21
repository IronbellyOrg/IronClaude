4f2e9c396686681175ab04897509cc81257de9e2
Review one task for spec compliance.

Task brief: ## Task 1: Exempt the four refusal codes in `_freeze_codes` in src/superclaude/cli/sweep/classify.py

Covers: REQ-1363001

First step (F-2), before any edit: run `uv run --extra dev mypy src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` from the repository root and save its output to `./artifacts/t1-mypy-before.txt`.

In `src/superclaude/cli/sweep/classify.py`, add a module constant directly after `_RULING_HALT_CODES` (line 105): `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")`, with a one-line comment above it that cites `WORKER-CONTRACT.md` line 355 (input and review refusals that the contract exempts from a freeze). Change the filter in `_freeze_codes` (lines 189 to 190) so that it drops a code when it equals `_RESUME_CODE` or is in `_REFUSAL_CODES`, for example `if c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects rule 4 in `_rule_waiting_signal` (lines 304 to 311, the "frozen plan" waiting explanation) and the failed branch of `policy_of` (lines 534 to 535); `classify_all` (lines 1111 and 1140) reads `policy_of`, so the frozen-worktree set and each row's `policy` follow without a further edit. Do not touch `policy_of` in this task.

Acceptance criteria:
- `_REFUSAL_CODES` holds exactly the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, sits after line 105 of `src/superclaude/cli/sweep/classify.py` and carries the one-line comment citing the contract line.
- `_freeze_codes` still drops `E-RESUME-NEEDED`, now also drops the four refusal codes, and keeps every other code including `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; it compares by equality, never by substring.
- The callers named in the grounding artifact keep working: `_rule_waiting_signal` (line 305) and `policy_of` (line 533) call `_freeze_codes` unchanged, and `classify_all` (lines 1111 and 1140) is not edited.
- `uv run pytest tests/sweep/test_classify.py -q` still passes, including the cases at lines 444 to 462 and line 2207.
Global constraints: 
- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.
Start sha: 4f2e9c396686681175ab04897509cc81257de9e2
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t1-mypy-before.txt b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t1-mypy-before.txt
new file mode 100644
index 000000000..bccb1ae07
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t1-mypy-before.txt
@@ -0,0 +1,72 @@
+src/superclaude/cli/sweep/classify.py:1117: error: Incompatible types in assignment (expression has type "tuple[str, ...]", variable has type "list[str]")  [assignment]
+src/superclaude/cli/sweep/classify.py:1130: error: No overload variant of "__add__" of "tuple" matches argument type "list[str]"  [operator]
+src/superclaude/cli/sweep/classify.py:1130: note: Possible overload variants:
+src/superclaude/cli/sweep/classify.py:1130: note:     def __add__(self, tuple[str, ...], /) -> tuple[str, ...]
+src/superclaude/cli/sweep/classify.py:1130: note:     def [_T] __add__(self, tuple[_T, ...], /) -> tuple[str | _T, ...]
+src/superclaude/cli/sweep/classify.py:1132: error: Argument 2 to "_force_unknown" has incompatible type "list[str]"; expected "tuple[str, ...]"  [arg-type]
+tests/sweep/test_classify.py:119: error: Returning Any from function declared to return "datetime"  [no-any-return]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "bool | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "OrcaObservation | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "ContractRecord | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "Path | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "datetime | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "int | None"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:175: error: Argument 1 to "SessionRow" has incompatible type "**dict[str, str | None]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:265: error: Returning Any from function declared to return "tuple[str, ...]"  [no-any-return]
+tests/sweep/test_classify.py:475: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:500: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:503: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:510: error: Argument 1 to "orca" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:766: error: "object" has no attribute "__iter__"; maybe "__dir__" or "__str__"? (not iterable)  [attr-defined]
+tests/sweep/test_classify.py:1534: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1534: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1551: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1551: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1561: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1561: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1593: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1621: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1621: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1640: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1640: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1653: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1653: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1664: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1664: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1673: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1673: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1684: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1684: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1697: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1697: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1707: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1707: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1718: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1718: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1799: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1799: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1895: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1895: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1929: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1929: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1947: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1947: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1956: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1956: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1985: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1985: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:1996: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:1996: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2015: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2015: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2027: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2027: error: Argument 2 to "tail" has incompatible type "**dict[str, datetime]"; expected "tuple[AskEvidence, ...]"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "str"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "bool"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "bool | None"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "tuple[str, ...]"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "tuple[PackageRecord, ...]"  [arg-type]
+tests/sweep/test_classify.py:2058: error: Argument 1 to "WorktreeState" has incompatible type "**dict[str, object]"; expected "str | None"  [arg-type]
+Found 68 errors in 2 files (checked 2 source files)
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 1f4394e3b..e49f0b07d 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -103,6 +103,8 @@ POLICY_FROZEN = "frozen"
 
 _RESUME_CODE = "E-RESUME-NEEDED"
 _RULING_HALT_CODES = ("E-HALT-QA", "E-NO-RULING")
+# Input and review refusals that WORKER-CONTRACT.md:355 exempts from a freeze.
+_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")
 _SETTLED_OUTCOMES = ("succeeded", "partial", "failed")
 _GUARD_REFUSED = "guard refused:"
 
@@ -187,7 +189,11 @@ def _stop_codes(contract: ContractRecord) -> tuple[str, ...]:
 
 
 def _freeze_codes(contract: ContractRecord) -> tuple[str, ...]:
-    return tuple(c for c in _stop_codes(contract) if c != _RESUME_CODE)
+    return tuple(
+        c
+        for c in _stop_codes(contract)
+        if c != _RESUME_CODE and c not in _REFUSAL_CODES
+    )
 
 
 def _ruling_halt(contract: ContractRecord) -> tuple[str, ...]:

Codegraph context
index_state: fresh
checked_at: 2026-12-20T23:38:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol _freeze_codes not in the diff (Q2b, Grep on word boundary, each Read): src/superclaude/cli/sweep/classify.py:309 (_rule_waiting_signal reads _freeze_codes), src/superclaude/cli/sweep/classify.py:537 (policy_of reads _freeze_codes). Both sit in the same file as the change and are intentionally unchanged by Task 1; classify_all reads policy_of.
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
